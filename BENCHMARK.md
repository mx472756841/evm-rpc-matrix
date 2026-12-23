# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-23T04:31:19Z` | Chains: `13` | Healthy public endpoints: `42/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `12/13` | `100.0%` | `12/12` | `8/12` | `12/12` | `11/12` |
| **dRPC** | `11/12` | `92.7%` | `2/11` | `9/11` | `11/11` | `1/11` |
| **Chain Official (per-chain)** | `11/11` | `100.0%` | `0/11` | `8/11` | `11/11` | `11/11` |
| **PublicNode** | `8/8` | `100.0%` | `2/8` | `5/8` | `8/8` | `8/8` |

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
| **PublicNode** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `123.2 / 297.1 ms` | `https://ethereum-rpc.publicnode.com` |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `222.6 / 520.8 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |
| **dRPC** | ✅ 100% | `0` | `1` blk | ✅ | ❌ | `106.6 / 130.3 ms` | `https://eth.drpc.org` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `208.4 / 219.4 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `58` | `1` blk | ✅ | ✅ | `123.1 / 176.0 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `58` | `10` blk | ✅ | ❌ | `97.4 / 99.9 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `58` | 429 | ✅ | ✅ | `104.5 / 107.9 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `221.2 / 233.8 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `37` | `100` blk | ✅ | ✅ | `119.9 / 123.7 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `34` | `100` blk | ✅ | ❌ | `122.7 / 127.2 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `34` | `1` blk | ✅ | ✅ | `121.1 / 145.0 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `216.2 / 220.8 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `120.1 / 125.1 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `345.9 / 420.1 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `100.2 / 104.3 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **PublicNode** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `120.3 / 144.5 ms` | `https://polygon-bor-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | `0` | `1` blk | ✅ | ✅ | `121.0 / 142.1 ms` | `https://polygon.drpc.org` |
| **BlockVectra** | ❌ Down | - | - | - | - | - | `https://api.blockvectra.com/v1/polygon_mainnet/public` (eth_getBlockByNumber failed on all sampl) |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `207.8 / 231.6 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `28` | `1` blk | ✅ | ✅ | `121.5 / 133.1 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `28` | Blocked/Err | ✅ | ✅ | `226.7 / 239.4 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ⚠️ 20% | ⚠️ `33` | `1` blk (addr) | ✅ | ❌ | `205.7 / 205.7 ms` | `https://bsc.drpc.org` |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `215.7 / 221.3 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `11` | `100` blk | ✅ | ❌ | `120.7 / 130.1 ms` | `https://hyperliquid.drpc.org` |
| **Hyperliquid Official** | ✅ 100% | ⚠️ `11` | `1` blk | ✅ | ✅ | `254.2 / 355.5 ms` | `https://rpc.hyperliquid.xyz/evm` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ❌ | `209.2 / 233.2 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `12` | `1` blk | ✅ | ✅ | `120.5 / 130.5 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ✅ | `251.3 / 265.9 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `206.7 / 292.7 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `216.8 / 232.4 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `5` | `1` blk | ✅ | ✅ | `150.0 / 505.8 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `200.2 / 277.3 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `107.0 / 179.9 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `211.9 / 227.1 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `179.4 / 252.4 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://worldchain.drpc.org` (eth_getBlockByNumber failed on all sampl) |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `211.6 / 218.8 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `6` | `1,000` blk | ✅ | ✅ | `219.3 / 292.0 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | ⚠️ `5` | `100` blk | ✅ | ❌ | `394.4 / 541.4 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `212.5 / 230.3 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ✅ | `448.7 / 511.4 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `13` | `100` blk | ✅ | ❌ | `245.2 / 317.6 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `211.3 / 221.7 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `95` | `100` blk | ✅ | ✅ | `117.5 / 124.8 ms` | `https://rpc.mainnet.chain.robinhood.com` |
