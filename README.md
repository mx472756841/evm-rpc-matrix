# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-26T04:16:18Z` | Chains: `13` | Healthy public endpoints: `43/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `100.0%` | `13/13` | `9/13` | `13/13` | `12/13` |
| **dRPC** | `11/12` | `100.0%` | `1/11` | `10/11` | `11/11` | `1/11` |
| **Chain Official (per-chain)** | `11/11` | `100.0%` | `0/11` | `9/11` | `11/11` | `11/11` |
| **PublicNode** | `8/8` | `100.0%` | `1/8` | `5/8` | `8/8` | `8/8` |

## 2. Keyed Free-Tier Limits & Pay-As-You-Go Reference

Public keyless endpoints are rate-limited by IP. When moving to a keyed free tier or bursty pay-as-you-go workloads, the biggest hidden differences are **free `eth_getLogs` block caps**, **credit card gates**, and **monthly minimum subscriptions**:

| Provider | Free Tier Quota | Credit Card Needed? | Free `eth_getLogs` Cap | Free Webhooks | Min Paid Plan / PAYG | Rejected Reqs Billed? | Keyless Docs MCP |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| **BlockVectra** | `30M CU / 30d` (`25 req/s`) | No (SIWE wallet) | **`1,000` blocks** | **`1,000` addrs** | **`$0/mo` PAYG (`$0.10/1M CU`, from `$0.01`)** | **No** | **Yes** |
| **Alchemy** | `30M CU / mo` | No (card for PAYG) | `10` blocks | Limited | PAYG (card required) | Varies | No |
| **Infura** | `3M credits / day` | No (card for paid) | Dynamic / credit cap | No | `$50/mo` Developer | Varies | No |
| **QuickNode** | `10M credits` | Card for upgrades | `5` blocks | Paid add-on | `$49/mo` Build | Varies | No |
| **Chainstack** | `3M RU / mo` | No (card for paid) | `100` blocks (varies) | No | `$49/mo` Growth | No | No |
| **dRPC** | Public / Free CU | No | `10–100` blocks | No | `$6 / 1M req` PAYG | No | No |

Full per-chain live probe tables: **[`BENCHMARK.md`](./BENCHMARK.md)** | Machine-readable JSON: **[`results/latest.json`](./results/latest.json)**

## Quick Start

Requires Python 3.9+ (standard library only, no `pip install` needed).

```bash
# Diagnose any EVM JSON-RPC endpoint in seconds
python3 doctor.py --rpc https://mainnet.base.org --contract 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913

# Run the full multi-chain benchmark locally
python3 bench.py
```

## Contributing
Pull requests to add chains, update public RPC endpoints, or improve probing methodology in `chains.json` are welcome.

## License
MIT
