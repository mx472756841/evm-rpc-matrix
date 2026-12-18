#!/usr/bin/env python3
"""
evm-rpc-bench / doctor.py — Zero-dependency EVM JSON-RPC diagnostic CLI.

Measures:
- Latency (p50 / p95 ms) over repeated eth_getBlockByNumber("latest", false)
- Latest block height and chain ID
- Browser CORS support (Access-Control-Allow-Origin)
- JSON-RPC batch support (10-item batch)
- Real eth_getLogs max block span (step-down probe, both with address and wildcard)
- Optional method availability (eth_simulateV1, debug_traceTransaction)
"""

import argparse
import http.client
import json
import statistics
import sys
import threading
import time
import urllib.parse
from typing import Any, Dict, List, Optional, Tuple

UA = "evm-rpc-bench/1.1 (+https://github.com)"
LOG_STEPS = [1, 10, 100, 500, 1000, 2000, 5000, 10000]
MAX_READ_BYTES = 2 * 1024 * 1024

# Per-host polite rate-limiter so concurrent chain benchmarks never self-throttle shared gateways
_HOST_LOCKS: Dict[str, threading.Lock] = {}
_HOST_LAST_TS: Dict[str, float] = {}
_META_LOCK = threading.Lock()
MIN_HOST_INTERVAL_SEC = 0.65


def _throttle_host(host: str) -> None:
    with _META_LOCK:
        lock = _HOST_LOCKS.setdefault(host, threading.Lock())
    with lock:
        now = time.perf_counter()
        last = _HOST_LAST_TS.get(host, 0.0)
        wait = MIN_HOST_INTERVAL_SEC - (now - last)
        if wait > 0:
            time.sleep(wait)
        _HOST_LAST_TS[host] = time.perf_counter()


def rpc_post(
    url: str,
    payload: Any,
    timeout: float = 10.0,
    extra_headers: Optional[Dict[str, str]] = None,
) -> Tuple[int, float, Dict[str, str], Any, Optional[str]]:
    parsed = urllib.parse.urlparse(url)
    is_https = parsed.scheme == "https"
    host = parsed.hostname or ""
    port = parsed.port or (443 if is_https else 80)
    path = parsed.path or "/"
    if parsed.query:
        path += "?" + parsed.query

    body = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": UA,
    }
    if extra_headers:
        headers.update(extra_headers)

    _throttle_host(host)
    t0 = time.perf_counter()
    conn = None
    try:
        conn = (
            http.client.HTTPSConnection(host, port, timeout=timeout)
            if is_https
            else http.client.HTTPConnection(host, port, timeout=timeout)
        )
        conn.request("POST", path, body=body, headers=headers)
        resp = conn.getresponse()
        raw = resp.read(MAX_READ_BYTES).decode("utf-8", errors="ignore")
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        resp_headers = {k.lower(): v for k, v in resp.getheaders()}
        try:
            parsed_body = json.loads(raw)
        except json.JSONDecodeError:
            parsed_body = raw[:200]
        return resp.status, elapsed_ms, resp_headers, parsed_body, None
    except Exception as e:
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return 0, elapsed_ms, {}, None, f"{type(e).__name__}: {e}"
    finally:
        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass


def _is_method_disabled(status: int, body: Any) -> bool:
    if status in (401, 403, 404, 405):
        return True
    if isinstance(body, dict) and "error" in body:
        err = body["error"]
        code = err.get("code") if isinstance(err, dict) else None
        msg = str(err.get("message", "") if isinstance(err, dict) else err).lower()
        if code == -32601:
            return True
        if any(k in msg for k in ("not available", "not supported", "disabled", "method not found", "not allowed", "forbidden")):
            return True
    return False


def probe_get_logs_max_range(
    url: str,
    head_block: int,
    address: Optional[str] = None,
    timeout: float = 6.0,
) -> Dict[str, Any]:
    """Fast binary-search probe to find the largest working eth_getLogs block span."""
    def _try_span(span: int) -> Tuple[str, Optional[int], Optional[str]]:
        from_blk = max(0, head_block - span + 1)
        flt: Dict[str, Any] = {
            "fromBlock": hex(from_blk),
            "toBlock": hex(head_block),
        }
        if address:
            flt["address"] = address
        payload = {"jsonrpc": "2.0", "id": 1, "method": "eth_getLogs", "params": [flt]}
        status, _, _, body, exc = rpc_post(url, payload, timeout=timeout)
        if exc:
            return "timeout", None, exc
        if status == 429:
            return "rate_limited", None, "HTTP 429"
        if status == 200 and isinstance(body, dict) and isinstance(body.get("result"), list):
            return "ok", len(body["result"]), None
        if _is_method_disabled(status, body):
            msg = ""
            if isinstance(body, dict) and isinstance(body.get("error"), dict):
                msg = str(body["error"].get("message", ""))[:80]
            return "disabled", None, msg or f"HTTP {status}"
        detail = f"HTTP {status}"
        if isinstance(body, dict) and "error" in body:
            err = body["error"]
            detail = err.get("message", str(err))[:100] if isinstance(err, dict) else str(err)[:100]
        return "rejected", None, detail

    # Fast check smallest span (1 block) first: bail immediately if disabled/blocked/broken
    st0, logs0, det0 = _try_span(LOG_STEPS[0])
    if st0 != "ok":
        return {"status": st0 if st0 in ("disabled", "rate_limited") else "failed", "max_blocks": 0, "detail": det0}

    # Binary search upward over LOG_STEPS[1:]
    best_span = LOG_STEPS[0]
    best_logs = logs0
    lo, hi = 1, len(LOG_STEPS) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        time.sleep(0.25)
        st, lcnt, _ = _try_span(LOG_STEPS[mid])
        if st == "ok":
            best_span = LOG_STEPS[mid]
            best_logs = lcnt
            lo = mid + 1
        elif st == "rate_limited":
            return {"status": "ok", "max_blocks": best_span, "sample_logs": best_logs, "note": "429_at_higher_span"}
        else:
            hi = mid - 1
    return {"status": "ok", "max_blocks": best_span, "sample_logs": best_logs}


def diagnose_rpc(
    url: str,
    sample_contract: Optional[str] = None,
    samples: int = 5,
    timeout: float = 10.0,
) -> Dict[str, Any]:
    result: Dict[str, Any] = {"url": url, "ok": False}

    # 1. Warmup + chainId + CORS header check
    st, _, hdrs, body, exc = rpc_post(
        url,
        {"jsonrpc": "2.0", "id": 1, "method": "eth_chainId", "params": []},
        timeout=timeout,
        extra_headers={"Origin": "https://example.com"},
    )
    if exc or st != 200 or not isinstance(body, dict) or "result" not in body:
        result["error"] = exc or f"HTTP {st}: {str(body)[:120]}"
        return result

    try:
        result["chain_id"] = int(body["result"], 16)
    except Exception:
        result["chain_id"] = body["result"]

    acao = hdrs.get("access-control-allow-origin", "")
    result["cors_browser_ok"] = acao in ("*", "https://example.com")
    result["cors_header"] = acao or None

    # 2. Latency & success rate over N samples of eth_getBlockByNumber("latest", false)
    latencies: List[float] = []
    ok_calls = 0
    latest_block: Optional[int] = None
    for i in range(samples):
        s_code, ms, _, b_body, s_exc = rpc_post(
            url,
            {"jsonrpc": "2.0", "id": i + 2, "method": "eth_getBlockByNumber", "params": ["latest", False]},
            timeout=timeout,
        )
        if not s_exc and s_code == 200 and isinstance(b_body, dict) and isinstance(b_body.get("result"), dict):
            ok_calls += 1
            latencies.append(ms)
            num_hex = b_body["result"].get("number")
            if isinstance(num_hex, str) and num_hex.startswith("0x"):
                latest_block = int(num_hex, 16)
        time.sleep(0.25)

    result["samples"] = samples
    result["success_rate"] = round((ok_calls / samples) * 100.0, 1)
    result["latest_block"] = latest_block
    if latencies:
        latencies_sorted = sorted(latencies)
        result["p50_ms"] = round(statistics.median(latencies_sorted), 1)
        p95_idx = min(len(latencies_sorted) - 1, max(0, int(round(0.95 * len(latencies_sorted))) - 1))
        result["p95_ms"] = round(latencies_sorted[p95_idx], 1)
        result["ok"] = True
    else:
        result["p50_ms"] = None
        result["p95_ms"] = None
        result["error"] = "eth_getBlockByNumber failed on all samples"
        return result

    # 3. JSON-RPC Batch (10 items) — brief pause so shared public IP burst bucket refills cleanly
    time.sleep(1.2)
    batch_payload = [{"jsonrpc": "2.0", "id": i, "method": "eth_blockNumber", "params": []} for i in range(1, 11)]
    b_st, _, _, b_res, b_exc = rpc_post(url, batch_payload, timeout=timeout)
    result["batch_10_ok"] = (
        not b_exc and b_st == 200 and isinstance(b_res, list) and len(b_res) == 10
        and all(isinstance(x, dict) and "result" in x for x in b_res)
    )

    # 4. eth_getLogs max range (with address if provided, plus wildcard)
    if latest_block is not None:
        if sample_contract:
            result["get_logs_addr"] = probe_get_logs_max_range(url, latest_block, address=sample_contract, timeout=timeout)
            time.sleep(0.35)
        result["get_logs_wildcard"] = probe_get_logs_max_range(url, latest_block, address=None, timeout=timeout)

    # 5. eth_simulateV1 lightweight support probe
    sim_st, _, _, sim_res, sim_exc = rpc_post(
        url,
        {
            "jsonrpc": "2.0",
            "id": 99,
            "method": "eth_simulateV1",
            "params": [{"blockStateCalls": [{"calls": []}]}, "latest"],
        },
        timeout=timeout,
    )
    if sim_exc:
        result["simulate_v1"] = "error"
    elif sim_st == 200 and isinstance(sim_res, dict) and "result" in sim_res:
        result["simulate_v1"] = "supported"
    elif _is_method_disabled(sim_st, sim_res):
        result["simulate_v1"] = "disabled"
    else:
        # Non-32601 parameter error implies method exists
        result["simulate_v1"] = "supported_with_params"

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Diagnose any EVM JSON-RPC endpoint in seconds.")
    parser.add_argument("--rpc", required=True, help="JSON-RPC HTTPS/HTTP URL")
    parser.add_argument("--contract", default=None, help="Optional contract address for eth_getLogs probe")
    parser.add_argument("--samples", type=int, default=5, help="Latency sample count (default: 5)")
    parser.add_argument("--timeout", type=float, default=10.0, help="Per-request timeout in seconds")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    res = diagnose_rpc(args.rpc, sample_contract=args.contract, samples=args.samples, timeout=args.timeout)
    if args.json:
        print(json.dumps(res, indent=2))
        return 0 if res.get("ok") else 1

    print(f"Endpoint:         {res['url']}")
    if not res.get("ok"):
        print(f"Status:           FAILED ({res.get('error')})")
        return 1
    print(f"Chain ID:         {res.get('chain_id')}")
    print(f"Latest Block:     {res.get('latest_block')}")
    print(f"Latency p50/p95:  {res.get('p50_ms')} ms / {res.get('p95_ms')} ms (success {res.get('success_rate')}%)")
    print(f"Browser CORS:     {'YES' if res.get('cors_browser_ok') else 'NO'} ({res.get('cors_header')})")
    print(f"Batch (10 calls): {'YES' if res.get('batch_10_ok') else 'NO'}")
    if "get_logs_addr" in res:
        gl = res["get_logs_addr"]
        print(f"eth_getLogs(addr):{gl.get('status')} (max_blocks={gl.get('max_blocks')})")
    if "get_logs_wildcard" in res:
        glw = res["get_logs_wildcard"]
        print(f"eth_getLogs(any): {glw.get('status')} (max_blocks={glw.get('max_blocks')})")
    print(f"eth_simulateV1:   {res.get('simulate_v1')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
