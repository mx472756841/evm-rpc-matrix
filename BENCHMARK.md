# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-29T05:40:32Z` | Chains: `13` | Healthy public endpoints: `43/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `100.0%` | `13/13` | `9/13` | `13/13` | `13/13` |
| **dRPC** | `11/12` | `98.2%` | `1/11` | `9/11` | `11/11` | `1/11` |
| **Chain Official (per-chain)** | `11/11` | `98.2%` | `0/11` | `8/11` | `11/11` | `11/11` |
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
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `128.8 / 247.3 ms` | `https://ethereum-rpc.publicnode.com` |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `199.9 / 201.5 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |
| **dRPC** | ✅ 100% | `1` | `1` blk | ✅ | ❌ | `88.8 / 107.6 ms` | `https://eth.drpc.org` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `200.8 / 230.3 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `52` | `1` blk | ✅ | ✅ | `128.7 / 181.2 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `52` | `10` blk | ✅ | ❌ | `96.4 / 100.5 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `52` | 429 | ✅ | ✅ | `117.6 / 142.7 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `194.8 / 235.7 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `34` | `100` blk | ✅ | ✅ | `125.2 / 131.5 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `33` | `100` blk | ✅ | ❌ | `107.8 / 122.9 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `32` | `1` blk | ✅ | ✅ | `128.1 / 165.0 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `197.3 / 206.0 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ✅ | `126.2 / 200.9 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ✅ | `215.6 / 397.3 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ❌ | `94.6 / 101.0 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `201.2 / 226.6 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `51.2 / 77.3 ms` | `https://polygon.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `120.9 / 273.5 ms` | `https://polygon-bor-rpc.publicnode.com` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `1` blk (addr) | ✅ | ✅ | `194.3 / 211.4 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `26` | `1` blk | ✅ | ✅ | `129.0 / 132.4 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `26` | Blocked/Err | ✅ | ✅ | `290.3 / 301.5 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `202.5 / 207.8 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `11` | `100` blk | ✅ | ❌ | `221.5 / 236.8 ms` | `https://hyperliquid.drpc.org` |
| **Hyperliquid Official** | ✅ 80% | ⚠️ `11` | `1` blk (addr) | ✅ | ✅ | `138.7 / 141.2 ms` | `https://rpc.hyperliquid.xyz/evm` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `196.7 / 215.4 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `11` | `1` blk | ✅ | ✅ | `113.5 / 143.3 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `13` | `1,000` blk | ✅ | ✅ | `226.2 / 312.3 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `11` | `100` blk | ✅ | ❌ | `201.9 / 242.3 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `202.9 / 213.4 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `117.8 / 129.4 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `219.1 / 233.1 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `107.2 / 187.4 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `197.2 / 208.6 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `85.7 / 96.5 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ✅ 100% | ⚠️ `6` | Blocked/Err | ✅ | ❌ | `238.0 / 285.9 ms` | `https://worldchain.drpc.org` |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `202.8 / 240.3 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `6` | `1,000` blk | ✅ | ✅ | `228.2 / 3756.8 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 80% | ⚠️ `6` | `100` blk | ✅ | ❌ | `394.1 / 469.6 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `197.4 / 213.4 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `13` | `100` blk | ✅ | ✅ | `450.7 / 525.8 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `13` | `100` blk | ✅ | ❌ | `264.4 / 510.6 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `197.4 / 198.8 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `45` | `1` blk | ✅ | ✅ | `109.5 / 156.4 ms` | `https://rpc.mainnet.chain.robinhood.com` |
