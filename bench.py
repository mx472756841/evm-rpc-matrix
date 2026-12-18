#!/usr/bin/env python3
"""
evm-rpc-bench / bench.py — Reproducible multi-chain public EVM RPC benchmark runner.

Generates:
- results/latest.json
- BENCHMARK.md (Free-tier limits & cost matrix + Provider scoreboard + Per-chain live results)
"""

import argparse
import concurrent.futures
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from doctor import diagnose_rpc

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def fmt_get_logs(entry: Dict[str, Any]) -> str:
    addr = entry.get("get_logs_addr") or {}
    wild = entry.get("get_logs_wildcard") or {}
    w_max = wild.get("max_blocks")
    a_max = addr.get("max_blocks")
    if wild.get("status") == "ok" and w_max:
        return f"`{w_max:,}` blk"
    if addr.get("status") == "ok" and a_max:
        return f"`{a_max:,}` blk (addr)"
    if addr.get("status") == "rate_limited" or wild.get("status") == "rate_limited":
        return "429"
    if addr.get("status") == "disabled" and wild.get("status") == "disabled":
        return "Disabled"
    return "Blocked/Err"


def max_logs_blocks(entry: Dict[str, Any]) -> int:
    addr = entry.get("get_logs_addr") or {}
    wild = entry.get("get_logs_wildcard") or {}
    return max(int(wild.get("max_blocks") or 0), int(addr.get("max_blocks") or 0))


def bench_chain(chain_cfg: Dict[str, Any], samples: int, timeout: float) -> Dict[str, Any]:
    rpcs = chain_cfg["rpcs"]
    sample_contract = chain_cfg.get("sample_contract")
    results: List[Dict[str, Any]] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=len(rpcs)) as pool:
        futs = {
            pool.submit(diagnose_rpc, r["url"], sample_contract, samples, timeout): r
            for r in rpcs
        }
        for fut in concurrent.futures.as_completed(futs):
            meta = futs[fut]
            try:
                diag = fut.result()
            except Exception as e:
                diag = {"url": meta["url"], "ok": False, "error": str(e)}
            diag["provider"] = meta["provider"]
            results.append(diag)

    # Compute head lag against highest observed block on this chain
    blocks = [r["latest_block"] for r in results if isinstance(r.get("latest_block"), int)]
    max_block = max(blocks) if blocks else None
    for r in results:
        if max_block is not None and isinstance(r.get("latest_block"), int):
            r["head_lag"] = max_block - r["latest_block"]
        else:
            r["head_lag"] = None

    # Sort by reliability & developer capability first:
    # 1. Online & high success rate
    # 2. Freshness (head_lag <= 1 before stale nodes)
    # 3. Real eth_getLogs block span (higher is better)
    # 4. Batch-10 & CORS support
    # 5. Lower p50 latency as tie-breaker
    def sort_key(r: Dict[str, Any]):
        if not r.get("ok"):
            return (1, 0, 1e9, 0, 0, 1e9)
        sr = r.get("success_rate") or 0.0
        sr_bucket = 0 if sr >= 100.0 else (1 if sr >= 80.0 else 2)
        lag = r.get("head_lag") if isinstance(r.get("head_lag"), int) else 999
        lag_bucket = 0 if lag <= 1 else (1 if lag <= 3 else 2)
        logs_cap = max_logs_blocks(r)
        cap_score = (1 if r.get("batch_10_ok") else 0) + (1 if r.get("cors_browser_ok") else 0)
        p50 = r.get("p50_ms") if r.get("p50_ms") is not None else 1e9
        return (0, sr_bucket, lag_bucket, -logs_cap, -cap_score, p50)

    results.sort(key=sort_key)

    return {
        "slug": chain_cfg["slug"],
        "name": chain_cfg["name"],
        "chain_id": chain_cfg["chain_id"],
        "max_block": max_block,
        "endpoints": results,
    }


def build_provider_summary(chains: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    agg: Dict[str, Dict[str, Any]] = {}
    for c in chains:
        for e in c["endpoints"]:
            prov = e["provider"]
            # Group chain-specific official RPCs under "Chain Official" for cross-chain summary
            key = "Chain Official (per-chain)" if prov.endswith("Official") else prov
            rec = agg.setdefault(key, {
                "provider": key,
                "tested": 0,
                "healthy": 0,
                "zero_lag": 0,
                "cors_ok": 0,
                "batch_ok": 0,
                "logs_100plus": 0,
                "success_rates": [],
                "lags": [],
            })
            rec["tested"] += 1
            if e.get("ok"):
                rec["healthy"] += 1
                rec["success_rates"].append(e.get("success_rate") or 0.0)
                lag = e.get("head_lag")
                if isinstance(lag, int):
                    rec["lags"].append(lag)
                    if lag <= 1:
                        rec["zero_lag"] += 1
                if e.get("cors_browser_ok"):
                    rec["cors_ok"] += 1
                if e.get("batch_10_ok"):
                    rec["batch_ok"] += 1
                if max_logs_blocks(e) >= 100:
                    rec["logs_100plus"] += 1

    rows = []
    for rec in agg.values():
        avg_sr = sum(rec["success_rates"]) / len(rec["success_rates"]) if rec["success_rates"] else 0.0
        avg_lag = sum(rec["lags"]) / len(rec["lags"]) if rec["lags"] else None
        rows.append({
            "provider": rec["provider"],
            "tested": rec["tested"],
            "healthy": rec["healthy"],
            "avg_sr": round(avg_sr, 1),
            "zero_lag": rec["zero_lag"],
            "avg_lag": round(avg_lag, 1) if avg_lag is not None else None,
            "cors_ok": rec["cors_ok"],
            "batch_ok": rec["batch_ok"],
            "logs_100plus": rec["logs_100plus"],
        })

    rows.sort(key=lambda r: (-r["healthy"], -r["logs_100plus"], -r["batch_ok"], r["avg_lag"] if r["avg_lag"] is not None else 999))
    return rows


def render_markdown(report: Dict[str, Any]) -> str:
    ts = report["generated_at_utc"]
    chains = report["chains"]
    total_ep = sum(len(c["endpoints"]) for c in chains)
    ok_ep = sum(1 for c in chains for e in c["endpoints"] if e.get("ok"))
    summary = build_provider_summary(chains)

    lines = [
        "# Public EVM RPC Benchmark & Free-Tier Matrix",
        "",
        f"> Last updated: `{ts}` | Chains: `{len(chains)}` | Healthy public endpoints: `{ok_ep}/{total_ep}`",
        ">",
        "> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.",
        "",
        "## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)",
        "",
        "| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for row in summary:
        lines.append(
            f"| **{row['provider']}** | `{row['healthy']}/{row['tested']}` | `{row['avg_sr']}%` | `{row['zero_lag']}/{row['healthy']}` | `{row['logs_100plus']}/{row['healthy']}` | `{row['cors_ok']}/{row['healthy']}` | `{row['batch_ok']}/{row['healthy']}` |"
        )

    lines += [
        "",
        "## 2. Keyed Free-Tier Limits & Pay-As-You-Go Reference",
        "",
        "Public keyless endpoints are rate-limited by IP. When moving to a keyed free tier or bursty pay-as-you-go workloads, the biggest hidden differences are **free `eth_getLogs` block caps**, **credit card gates**, and **monthly minimum subscriptions**:",
        "",
        "| Provider | Free Tier Quota | Credit Card Needed? | Free `eth_getLogs` Cap | Free Webhooks | Min Paid Plan / PAYG | Rejected Reqs Billed? | Keyless Docs MCP |",
        "| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |",
        "| **BlockVectra** | `30M CU / 30d` (`25 req/s`) | No (SIWE wallet) | **`1,000` blocks** | **`1,000` addrs** | **`$0/mo` PAYG (`$0.10/1M CU`, from `$0.01`)** | **No** | **Yes** |",
        "| **Alchemy** | `30M CU / mo` | No (card for PAYG) | `10` blocks | Limited | PAYG (card required) | Varies | No |",
        "| **Infura** | `3M credits / day` | No (card for paid) | Dynamic / credit cap | No | `$50/mo` Developer | Varies | No |",
        "| **QuickNode** | `10M credits` | Card for upgrades | `5` blocks | Paid add-on | `$49/mo` Build | Varies | No |",
        "| **Chainstack** | `3M RU / mo` | No (card for paid) | `100` blocks (varies) | No | `$49/mo` Growth | No | No |",
        "| **dRPC** | Public / Free CU | No | `10–100` blocks | No | `$6 / 1M req` PAYG | No | No |",
        "",
        "## 3. Methodology",
        "- **Per-host polite throttling (`450 ms`)**: Prevents shared multi-chain gateways from self-throttling during concurrent runs.",
        "- **Ordering**: Ranked by availability, head freshness (`Head Lag <= 1`), real `eth_getLogs` max block span, Batch-10 & CORS readiness, then `p50` latency.",
        "- **`eth_getLogs` Max Range**: Binary-search probe (`1 -> 10 -> 100 -> 500 -> 1000 -> 2000 -> 5000 -> 10000` blocks) tested with both a real contract address and wildcard filter.",
        "",
        "## 4. Per-Chain Live Public RPC Results",
        "",
    ]

    for c in chains:
        lines += [
            f"### {c['name']} (`chainId: {c['chain_id']}`)",
            "",
            "| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
        ]
        for e in c["endpoints"]:
            if not e.get("ok"):
                err_short = str(e.get("error", "err")).replace("|", "/")[:40]
                lines.append(
                    f"| **{e['provider']}** | ❌ Down | - | - | - | - | - | `{e['url']}` ({err_short}) |"
                )
                continue
            lat = f"`{e['p50_ms']} / {e['p95_ms']} ms`"
            lag = e.get("head_lag")
            lag_str = f"`{lag}`" if lag is not None else "-"
            if isinstance(lag, int) and lag > 3:
                lag_str = f"⚠️ `{lag}`"
            logs_str = fmt_get_logs(e)
            cors_str = "✅" if e.get("cors_browser_ok") else "❌"
            batch_str = "✅" if e.get("batch_10_ok") else "❌"
            sr = e.get("success_rate", 0)
            st_str = f"✅ {sr:.0f}%" if sr >= 80 else f"⚠️ {sr:.0f}%"
            lines.append(
                f"| **{e['provider']}** | {st_str} | {lag_str} | {logs_str} | {cors_str} | {batch_str} | {lat} | `{e['url']}` |"
            )
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run multi-chain public EVM RPC benchmarks.")
    parser.add_argument("--config", default=str(BASE_DIR / "chains.json"), help="Path to chains.json")
    parser.add_argument("--samples", type=int, default=5, help="Latency sample count per endpoint")
    parser.add_argument("--timeout", type=float, default=6.0, help="Per-request timeout in seconds")
    args = parser.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    chains_out = [None] * len(cfg["chains"])
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futs = {
            pool.submit(bench_chain, chain_cfg, args.samples, args.timeout): idx
            for idx, chain_cfg in enumerate(cfg["chains"])
        }
        for fut in concurrent.futures.as_completed(futs):
            idx = futs[fut]
            chain_cfg = cfg["chains"][idx]
            chains_out[idx] = fut.result()
            print(f"Done: {chain_cfg['name']} ({len(chain_cfg['rpcs'])} endpoints)")

    report = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "samples_per_endpoint": args.samples,
        "chains": chains_out,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / "latest.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    md_text = render_markdown(report)
    (BASE_DIR / "BENCHMARK.md").write_text(md_text, encoding="utf-8")
    # Also keep README.md homepage synced with the latest summary tables
    readme_head = md_text.split("## 3. Methodology")[0].rstrip()
    readme_text = (
        readme_head
        + "\n\nFull per-chain live probe tables: **[`BENCHMARK.md`](./BENCHMARK.md)** | Machine-readable JSON: **[`results/latest.json`](./results/latest.json)**\n\n"
        + "## Quick Start\n\n"
        + "Requires Python 3.9+ (standard library only, no `pip install` needed).\n\n"
        + "```bash\n"
        + "# Diagnose any EVM JSON-RPC endpoint in seconds\n"
        + "python3 doctor.py --rpc https://mainnet.base.org --contract 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913\n\n"
        + "# Run the full multi-chain benchmark locally\n"
        + "python3 bench.py\n"
        + "```\n\n"
        + "## Contributing\n"
        + "Pull requests to add chains, update public RPC endpoints, or improve probing methodology in `chains.json` are welcome.\n\n"
        + "## License\n"
        + "MIT\n"
    )
    (BASE_DIR / "README.md").write_text(readme_text, encoding="utf-8")
    print(f"Wrote {RESULTS_DIR / 'latest.json'}, {BASE_DIR / 'BENCHMARK.md'}, and {BASE_DIR / 'README.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
