# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-31T04:45:55Z` | Chains: `13` | Healthy public endpoints: `42/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `83.1%` | `13/13` | `9/13` | `13/13` | `11/13` |
| **Chain Official (per-chain)** | `11/11` | `100.0%` | `0/11` | `9/11` | `11/11` | `11/11` |
| **dRPC** | `10/12` | `100.0%` | `1/10` | `9/10` | `10/10` | `1/10` |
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
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `137.8 / 153.9 ms` | `https://ethereum-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | `1` | `1` blk | ✅ | ❌ | `69.1 / 77.5 ms` | `https://eth.drpc.org` |
| **BlockVectra** | ✅ 80% | `0` | `10` blk (addr) | ✅ | ✅ | `232.0 / 233.3 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | ⚠️ `51` | `1` blk | ✅ | ✅ | `130.2 / 145.4 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `52` | `10` blk | ✅ | ❌ | `74.8 / 78.1 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `52` | 429 | ✅ | ✅ | `95.3 / 99.5 ms` | `https://mainnet.base.org` |
| **BlockVectra** | ✅ 80% | `0` | `100` blk (addr) | ✅ | ✅ | `174.9 / 185.1 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Arbitrum Official** | ✅ 100% | ⚠️ `31` | `100` blk | ✅ | ✅ | `108.9 / 137.1 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `28` | `100` blk | ✅ | ❌ | `120.2 / 127.8 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `28` | `1` blk | ✅ | ✅ | `146.5 / 158.4 ms` | `https://arbitrum-one-rpc.publicnode.com` |
| **BlockVectra** | ✅ 80% | `0` | `100` blk (addr) | ✅ | ✅ | `177.7 / 180.6 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `179.9 / 275.0 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `130.9 / 135.1 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `212.1 / 271.8 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ❌ | `106.0 / 119.6 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **dRPC** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `61.5 / 69.8 ms` | `https://polygon.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `134.6 / 328.0 ms` | `https://polygon-bor-rpc.publicnode.com` |
| **BlockVectra** | ✅ 80% | `0` | Blocked/Err | ✅ | ❌ | `175.2 / 179.6 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | ⚠️ `15` | `1` blk | ✅ | ✅ | `149.6 / 441.0 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `15` | Blocked/Err | ✅ | ✅ | `231.7 / 237.4 ms` | `https://bsc-dataseed.bnbchain.org` |
| **BlockVectra** | ⚠️ 60% | `0` | Blocked/Err | ✅ | ❌ | `180.8 / 183.6 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Hyperliquid Official** | ✅ 100% | ⚠️ `11` | `1` blk | ✅ | ✅ | `123.7 / 137.1 ms` | `https://rpc.hyperliquid.xyz/evm` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `112.1 / 122.4 ms` | `https://hyperliquid.drpc.org` |
| **BlockVectra** | ⚠️ 60% | `0` | `100` blk (addr) | ✅ | ✅ | `174.6 / 189.1 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | ⚠️ `4` | `1` blk | ✅ | ✅ | `128.8 / 139.9 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `5` | `1,000` blk | ✅ | ✅ | `161.2 / 162.5 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `4` | `100` blk | ✅ | ❌ | `213.6 / 217.5 ms` | `https://unichain.drpc.org` |
| **BlockVectra** | ⚠️ 40% | `0` | `100` blk (addr) | ✅ | ✅ | `176.8 / 179.2 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `284.4 / 309.8 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `137.2 / 145.0 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `200.7 / 204.1 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `113.4 / 115.5 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `284.5 / 285.6 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `7` | `10` blk | ✅ | ✅ | `28.9 / 29.3 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://worldchain.drpc.org` (eth_getBlockByNumber failed on all sampl) |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `277.9 / 281.7 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `7` | `1,000` blk | ✅ | ✅ | `158.4 / 160.2 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `100` blk | ✅ | ❌ | `133.1 / 142.2 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `175.3 / 185.4 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `11` | `100` blk | ✅ | ✅ | `433.9 / 439.3 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `228.0 / 264.0 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `180.5 / 294.5 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `65` | `100` blk | ✅ | ✅ | `98.1 / 107.8 ms` | `https://rpc.mainnet.chain.robinhood.com` |
