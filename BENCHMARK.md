# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-30T04:40:00Z` | Chains: `13` | Healthy public endpoints: `43/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `100.0%` | `13/13` | `5/13` | `13/13` | `13/13` |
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

## 3. Methodology
- **Per-host polite throttling (`450 ms`)**: Prevents shared multi-chain gateways from self-throttling during concurrent runs.
- **Ordering**: Ranked by availability, head freshness (`Head Lag <= 1`), real `eth_getLogs` max block span, Batch-10 & CORS readiness, then `p50` latency.
- **`eth_getLogs` Max Range**: Binary-search probe (`1 -> 10 -> 100 -> 500 -> 1000 -> 2000 -> 5000 -> 10000` blocks) tested with both a real contract address and wildcard filter.

## 4. Per-Chain Live Public RPC Results

### Ethereum Mainnet (`chainId: 1`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `114.7 / 128.1 ms` | `https://ethereum-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | `1` | `1` blk | ✅ | ❌ | `57.5 / 75.6 ms` | `https://eth.drpc.org` |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `160.8 / 168.4 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `111.0 / 165.7 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `58` | `1` blk | ✅ | ✅ | `86.9 / 91.6 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `58` | `10` blk | ✅ | ❌ | `57.3 / 71.3 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `58` | 429 | ✅ | ✅ | `67.1 / 79.9 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `149.6 / 163.1 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `34` | `100` blk | ✅ | ✅ | `68.5 / 96.1 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `32` | `100` blk | ✅ | ❌ | `73.1 / 84.9 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `32` | `1` blk | ✅ | ✅ | `77.4 / 87.9 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `234.7 / 243.1 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `80.2 / 90.3 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `207.4 / 227.8 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ❌ | `55.6 / 57.5 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `102.6 / 162.6 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `59.2 / 93.6 ms` | `https://polygon.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `76.3 / 95.5 ms` | `https://polygon-bor-rpc.publicnode.com` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `113.5 / 170.9 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `27` | `1` blk | ✅ | ✅ | `75.8 / 82.3 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `27` | Blocked/Err | ✅ | ✅ | `162.3 / 178.6 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `96.0 / 138.1 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **Hyperliquid Official** | ✅ 100% | ⚠️ `11` | `100` blk | ✅ | ✅ | `207.1 / 225.8 ms` | `https://rpc.hyperliquid.xyz/evm` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `78.1 / 86.6 ms` | `https://hyperliquid.drpc.org` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `213.1 / 228.9 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `12` | `1` blk | ✅ | ✅ | `76.1 / 85.3 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `13` | `500` blk | ✅ | ✅ | `118.8 / 142.5 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `162.4 / 198.0 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `212.5 / 229.3 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `81.8 / 83.0 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `146.1 / 151.3 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `61.8 / 89.6 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `215.3 / 249.1 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `120.8 / 134.8 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `195.9 / 216.8 ms` | `https://worldchain.drpc.org` |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `223.2 / 286.8 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `7` | `1,000` blk | ✅ | ✅ | `149.1 / 227.8 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | ⚠️ `7` | `100` blk | ✅ | ❌ | `194.7 / 509.2 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `221.8 / 230.9 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `12` | `10` blk | ✅ | ✅ | `368.3 / 381.2 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `10` blk | ✅ | ❌ | `275.4 / 457.5 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | Disabled | ✅ | ✅ | `111.4 / 130.4 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `49` | `1` blk | ✅ | ✅ | `65.7 / 79.1 ms` | `https://rpc.mainnet.chain.robinhood.com` |
