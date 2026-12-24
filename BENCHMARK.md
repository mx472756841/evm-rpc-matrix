# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-24T04:38:05Z` | Chains: `13` | Healthy public endpoints: `43/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `100.0%` | `13/13` | `9/13` | `13/13` | `11/13` |
| **dRPC** | `11/12` | `92.7%` | `1/11` | `9/11` | `11/11` | `1/11` |
| **Chain Official (per-chain)** | `11/11` | `100.0%` | `0/11` | `8/11` | `11/11` | `11/11` |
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

## 3. Methodology
- **Per-host polite throttling (`450 ms`)**: Prevents shared multi-chain gateways from self-throttling during concurrent runs.
- **Ordering**: Ranked by availability, head freshness (`Head Lag <= 1`), real `eth_getLogs` max block span, Batch-10 & CORS readiness, then `p50` latency.
- **`eth_getLogs` Max Range**: Binary-search probe (`1 -> 10 -> 100 -> 500 -> 1000 -> 2000 -> 5000 -> 10000` blocks) tested with both a real contract address and wildcard filter.

## 4. Per-Chain Live Public RPC Results

### Ethereum Mainnet (`chainId: 1`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `44.1 / 48.1 ms` | `https://ethereum-rpc.publicnode.com` |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `162.5 / 199.3 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |
| **dRPC** | ✅ 100% | `1` | `1` blk | ✅ | ❌ | `41.9 / 45.9 ms` | `https://eth.drpc.org` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `148.4 / 154.5 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `56` | `1` blk | ✅ | ✅ | `49.0 / 63.5 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `56` | `10` blk | ✅ | ❌ | `39.6 / 48.3 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `56` | 429 | ✅ | ✅ | `41.2 / 49.1 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `140.0 / 147.6 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `35` | `100` blk | ✅ | ✅ | `54.8 / 72.4 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `33` | `100` blk | ✅ | ❌ | `43.1 / 53.4 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `33` | `1` blk | ✅ | ✅ | `50.3 / 68.2 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `149.8 / 154.1 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ✅ | `44.4 / 46.3 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ✅ | `154.9 / 227.5 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ❌ | `67.2 / 71.4 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `147.5 / 156.1 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `39.4 / 45.8 ms` | `https://polygon.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `47.7 / 51.2 ms` | `https://polygon-bor-rpc.publicnode.com` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `152.5 / 156.4 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `27` | `1` blk | ✅ | ✅ | `39.0 / 46.6 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `27` | Blocked/Err | ✅ | ✅ | `43.0 / 75.3 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ❌ | `142.9 / 154.2 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `67.5 / 272.1 ms` | `https://hyperliquid.drpc.org` |
| **Hyperliquid Official** | ✅ 100% | ⚠️ `12` | `10` blk (addr) | ✅ | ✅ | `190.3 / 209.5 ms` | `https://rpc.hyperliquid.xyz/evm` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `172.1 / 436.9 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `12` | `1` blk | ✅ | ✅ | `45.3 / 66.4 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `13` | `1,000` blk | ✅ | ✅ | `76.6 / 147.2 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `135.1 / 142.5 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `145.0 / 155.6 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `7` | `1` blk | ✅ | ✅ | `53.4 / 55.9 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `7` | `10` blk | ✅ | ✅ | `55.8 / 57.6 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `7` | `10` blk | ✅ | ❌ | `70.6 / 84.5 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `146.9 / 158.4 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `52.6 / 82.4 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ⚠️ 20% | ⚠️ `8` | Blocked/Err | ✅ | ❌ | `103.4 / 103.4 ms` | `https://worldchain.drpc.org` |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ❌ | `149.2 / 174.9 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `6` | `1,000` blk | ✅ | ✅ | `74.9 / 128.0 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `100` blk | ✅ | ❌ | `91.6 / 103.6 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `150.9 / 160.6 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `13` | `10` blk | ✅ | ✅ | `302.1 / 311.8 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `13` | `10` blk | ✅ | ❌ | `163.8 / 173.9 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `148.2 / 163.4 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `42` | `100` blk | ✅ | ✅ | `56.5 / 146.3 ms` | `https://rpc.mainnet.chain.robinhood.com` |
