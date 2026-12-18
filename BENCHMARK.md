# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-18T08:12:42Z` | Chains: `13` | Healthy public endpoints: `43/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `97.4%` | `11/13` | `10/13` | `13/13` | `10/13` |
| **dRPC** | `11/12` | `100.0%` | `6/11` | `9/11` | `11/11` | `1/11` |
| **Chain Official (per-chain)** | `11/11` | `100.0%` | `6/11` | `8/11` | `11/11` | `11/11` |
| **PublicNode** | `8/8` | `100.0%` | `5/8` | `5/8` | `8/8` | `8/8` |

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
| **PublicNode** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `1875.2 / 2394.3 ms` | `https://ethereum-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | `0` | `1` blk | ✅ | ❌ | `1909.4 / 4098.8 ms` | `https://eth.drpc.org` |
| **BlockVectra** | ✅ 100% | `0` | `1` blk (addr) | ✅ | ✅ | `1408.9 / 3389.8 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `1891.6 / 5746.4 ms` | `https://base-rpc.publicnode.com` |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ❌ | `2490.2 / 3587.4 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `22` | `10` blk | ✅ | ❌ | `1466.3 / 2566.5 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `15` | 429 | ✅ | ✅ | `1263.3 / 4084.0 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `1652.3 / 3264.1 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **dRPC** | ✅ 100% | `2` | `100` blk | ✅ | ❌ | `1421.3 / 3901.8 ms` | `https://arbitrum.drpc.org` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `6` | `100` blk | ✅ | ✅ | `1278.4 / 3907.7 ms` | `https://arb1.arbitrum.io/rpc` |
| **PublicNode** | ✅ 100% | ⚠️ `8` | `1` blk | ✅ | ✅ | `1793.5 / 3380.8 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | `1` | `500` blk (addr) | ✅ | ✅ | `1525.1 / 2394.4 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `2199.2 / 5252.1 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | `0` | `1` blk | ✅ | ❌ | `2445.7 / 2590.0 ms` | `https://optimism.drpc.org` |
| **BlockVectra** | ⚠️ 67% | `2` | `100` blk (addr) | ✅ | ❌ | `3132.8 / 3775.8 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **dRPC** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `916.1 / 2257.2 ms` | `https://polygon.drpc.org` |
| **BlockVectra** | ✅ 100% | `1` | `100` blk (addr) | ✅ | ✅ | `1079.0 / 2260.2 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |
| **PublicNode** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `1607.1 / 3370.8 ms` | `https://polygon-bor-rpc.publicnode.com` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `1584.8 / 3265.0 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `7` | `1` blk | ✅ | ✅ | `960.9 / 1568.1 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `6` | Blocked/Err | ✅ | ✅ | `1493.3 / 1671.1 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `1` | `100` blk (addr) | ✅ | ✅ | `2162.3 / 3298.9 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **dRPC** | ✅ 100% | `1` | `100` blk | ✅ | ❌ | `2115.7 / 2607.0 ms` | `https://hyperliquid.drpc.org` |
| **Hyperliquid Official** | ✅ 100% | `0` | `1` blk (addr) | ✅ | ✅ | `1080.8 / 1509.5 ms` | `https://rpc.hyperliquid.xyz/evm` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `4869.8 / 5710.9 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `10` | `1` blk | ✅ | ✅ | `1208.0 / 1834.6 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `7` | `1,000` blk | ✅ | ✅ | `1709.5 / 3427.3 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `8` | `100` blk | ✅ | ❌ | `2617.2 / 2845.3 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `1557.9 / 3764.5 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | `0` | `10` blk | ✅ | ✅ | `3012.9 / 3670.7 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | `1` | `10` blk | ✅ | ❌ | `2973.4 / 3288.5 ms` | `https://berachain.drpc.org` |
| **BlockVectra** | ✅ 100% | `1` | `10` blk (addr) | ✅ | ✅ | `2861.1 / 3557.9 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `1664.2 / 2936.8 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | `1` | `10` blk | ✅ | ✅ | `2791.8 / 3101.5 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ✅ 100% | `2` | Blocked/Err | ✅ | ❌ | `1300.0 / 2526.6 ms` | `https://worldchain.drpc.org` |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Soneium Official** | ✅ 100% | `1` | `1,000` blk | ✅ | ✅ | `1576.8 / 1710.9 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | `1` | `100` blk | ✅ | ❌ | `1144.8 / 2226.6 ms` | `https://soneium.drpc.org` |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ❌ | `2040.1 / 2407.1 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `3251.4 / 3606.3 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `4` | `100` blk | ✅ | ✅ | `1938.4 / 2306.5 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `100` blk | ✅ | ❌ | `1950.8 / 2761.4 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Robinhood Official** | ✅ 100% | `0` | `100` blk | ✅ | ✅ | `1493.4 / 3152.3 ms` | `https://rpc.mainnet.chain.robinhood.com` |
| **BlockVectra** | ✅ 100% | ⚠️ `4` | `100` blk (addr) | ✅ | ✅ | `1537.7 / 1743.4 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
