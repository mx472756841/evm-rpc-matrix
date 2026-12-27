# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-27T03:56:01Z` | Chains: `13` | Healthy public endpoints: `42/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `100.0%` | `13/13` | `9/13` | `13/13` | `13/13` |
| **Chain Official (per-chain)** | `11/11` | `98.2%` | `0/11` | `9/11` | `11/11` | `11/11` |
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
| **PublicNode** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `120.9 / 126.2 ms` | `https://ethereum-rpc.publicnode.com` |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `218.4 / 241.3 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |
| **dRPC** | ✅ 100% | `0` | `1` blk | ✅ | ❌ | `95.9 / 104.0 ms` | `https://eth.drpc.org` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `212.2 / 222.3 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `52` | `1` blk | ✅ | ✅ | `114.4 / 125.8 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `52` | `10` blk | ✅ | ❌ | `66.6 / 113.3 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `52` | 429 | ✅ | ✅ | `105.8 / 109.7 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `210.7 / 218.6 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `32` | `100` blk | ✅ | ✅ | `116.5 / 132.9 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `30` | `100` blk | ✅ | ❌ | `108.8 / 117.0 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `30` | `1` blk | ✅ | ✅ | `119.3 / 151.1 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `210.8 / 239.2 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `117.9 / 129.4 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `203.8 / 297.9 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ❌ | `102.6 / 202.0 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `209.2 / 219.9 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `9` | `1` blk | ✅ | ✅ | `54.3 / 55.9 ms` | `https://polygon.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `9` | `1` blk | ✅ | ✅ | `116.3 / 121.5 ms` | `https://polygon-bor-rpc.publicnode.com` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `211.3 / 213.3 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `27` | `1` blk | ✅ | ✅ | `114.6 / 124.7 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `27` | Blocked/Err | ✅ | ✅ | `228.0 / 235.8 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `209.4 / 221.0 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `10` | `100` blk | ✅ | ❌ | `97.0 / 225.2 ms` | `https://hyperliquid.drpc.org` |
| **Hyperliquid Official** | ✅ 80% | ⚠️ `10` | `100` blk (addr) | ✅ | ✅ | `135.8 / 218.7 ms` | `https://rpc.hyperliquid.xyz/evm` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `210.4 / 212.4 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `11` | `1` blk | ✅ | ✅ | `131.9 / 189.8 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `12` | `1,000` blk | ✅ | ✅ | `206.6 / 219.5 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `11` | `100` blk | ✅ | ❌ | `202.8 / 220.1 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `206.2 / 207.7 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `117.3 / 128.1 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `201.8 / 204.6 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `101.2 / 113.8 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `211.1 / 256.7 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `114.9 / 145.3 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://worldchain.drpc.org` (eth_getBlockByNumber failed on all sampl) |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `205.8 / 250.2 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `7` | `1,000` blk | ✅ | ✅ | `202.2 / 222.7 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | ⚠️ `7` | `100` blk | ✅ | ❌ | `123.6 / 137.8 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `215.2 / 229.3 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `12` | `10` blk | ✅ | ✅ | `455.1 / 525.2 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `10` blk | ✅ | ❌ | `573.6 / 593.2 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `212.4 / 218.3 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `34` | `100` blk | ✅ | ✅ | `110.3 / 119.4 ms` | `https://rpc.mainnet.chain.robinhood.com` |
