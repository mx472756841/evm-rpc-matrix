# Public EVM RPC Benchmark & Free-Tier Matrix

> Last updated: `2026-12-18T08:16:18Z` | Chains: `13` | Healthy public endpoints: `42/44`
>
> Automated daily run via GitHub Actions using [`bench.py`](./bench.py) and [`doctor.py`](./doctor.py). All endpoints are probed with identical per-host throttled JSON-RPC requests. PRs to add or update endpoints are welcome.

## 1. Cross-Chain Public RPC Scoreboard (Live Daily Probe)

| Provider | Chains Healthy | Avg Success | Fresh Head (Lag <= 1) | `eth_getLogs` >= 100 blk | Browser CORS | Batch 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **BlockVectra** | `13/13` | `100.0%` | `13/13` | `10/13` | `13/13` | `11/13` |
| **Chain Official (per-chain)** | `11/11` | `100.0%` | `0/11` | `8/11` | `11/11` | `11/11` |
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
| **PublicNode** | ✅ 100% | `1` | `1` blk | ✅ | ✅ | `69.6 / 81.5 ms` | `https://ethereum-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | `1` | `1` blk | ✅ | ❌ | `64.8 / 83.1 ms` | `https://eth.drpc.org` |
| **BlockVectra** | ✅ 100% | `0` | `1` blk (addr) | ✅ | ❌ | `158.3 / 185.4 ms` | `https://api.blockvectra.com/v1/eth_mainnet/public` |

### Base Mainnet (`chainId: 8453`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `149.3 / 154.6 ms` | `https://api.blockvectra.com/v1/base_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `52` | `1` blk | ✅ | ✅ | `70.0 / 83.7 ms` | `https://base-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `52` | `10` blk | ✅ | ❌ | `41.9 / 55.1 ms` | `https://base.drpc.org` |
| **Base Official** | ✅ 100% | ⚠️ `52` | 429 | ✅ | ✅ | `55.3 / 67.9 ms` | `https://mainnet.base.org` |

### Arbitrum One (`chainId: 42161`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `157.6 / 190.6 ms` | `https://api.blockvectra.com/v1/arb_mainnet/public` |
| **Arbitrum Official** | ✅ 100% | ⚠️ `40` | `100` blk | ✅ | ✅ | `49.7 / 82.3 ms` | `https://arb1.arbitrum.io/rpc` |
| **dRPC** | ✅ 100% | ⚠️ `37` | `100` blk | ✅ | ❌ | `66.6 / 74.2 ms` | `https://arbitrum.drpc.org` |
| **PublicNode** | ✅ 100% | ⚠️ `37` | `1` blk | ✅ | ✅ | `62.1 / 83.7 ms` | `https://arbitrum-one-rpc.publicnode.com` |

### OP Mainnet (`chainId: 10`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `155.3 / 162.9 ms` | `https://api.blockvectra.com/v1/op_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `71.2 / 77.9 ms` | `https://optimism-rpc.publicnode.com` |
| **Optimism Official** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `206.6 / 322.1 ms` | `https://mainnet.optimism.io` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ❌ | `44.5 / 51.6 ms` | `https://optimism.drpc.org` |

### Polygon PoS (`chainId: 137`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `143.0 / 167.1 ms` | `https://api.blockvectra.com/v1/polygon_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `9` | `1` blk | ✅ | ✅ | `63.8 / 70.2 ms` | `https://polygon-bor-rpc.publicnode.com` |
| **dRPC** | ✅ 100% | ⚠️ `9` | `1` blk | ✅ | ✅ | `70.1 / 137.1 ms` | `https://polygon.drpc.org` |

### BNB Smart Chain (`chainId: 56`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `1` blk (addr) | ✅ | ✅ | `159.2 / 164.2 ms` | `https://api.blockvectra.com/v1/bsc_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `28` | `1` blk | ✅ | ✅ | `58.6 / 64.6 ms` | `https://bsc-rpc.publicnode.com` |
| **BNB Official** | ✅ 100% | ⚠️ `28` | Blocked/Err | ✅ | ✅ | `124.2 / 196.6 ms` | `https://bsc-dataseed.bnbchain.org` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://bsc.drpc.org` (HTTP 429: {'id': 1, 'jsonrpc': '2.0', 'e) |

### HyperEVM (`chainId: 999`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ❌ | `144.9 / 145.6 ms` | `https://api.blockvectra.com/v1/hyperevm_mainnet/public` |
| **dRPC** | ✅ 100% | ⚠️ `10` | `100` blk | ✅ | ❌ | `52.6 / 55.1 ms` | `https://hyperliquid.drpc.org` |
| **Hyperliquid Official** | ✅ 100% | ⚠️ `10` | `1` blk (addr) | ✅ | ✅ | `169.5 / 177.2 ms` | `https://rpc.hyperliquid.xyz/evm` |

### Unichain (`chainId: 130`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `143.4 / 157.5 ms` | `https://api.blockvectra.com/v1/unichain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `12` | `1` blk | ✅ | ✅ | `59.6 / 65.2 ms` | `https://unichain-rpc.publicnode.com` |
| **Unichain Official** | ✅ 100% | ⚠️ `13` | `1,000` blk | ✅ | ✅ | `88.7 / 196.0 ms` | `https://mainnet.unichain.org` |
| **dRPC** | ✅ 100% | ⚠️ `12` | `100` blk | ✅ | ❌ | `140.9 / 142.3 ms` | `https://unichain.drpc.org` |

### Berachain (`chainId: 80094`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `10` blk (addr) | ✅ | ✅ | `150.1 / 165.7 ms` | `https://api.blockvectra.com/v1/berachain_mainnet/public` |
| **PublicNode** | ✅ 100% | ⚠️ `6` | `1` blk | ✅ | ✅ | `64.1 / 94.6 ms` | `https://berachain-rpc.publicnode.com` |
| **Berachain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `149.5 / 152.7 ms` | `https://rpc.berachain.com` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ❌ | `35.8 / 42.9 ms` | `https://berachain.drpc.org` |

### World Chain (`chainId: 480`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `143.6 / 160.7 ms` | `https://api.blockvectra.com/v1/world_mainnet/public` |
| **World Chain Official** | ✅ 100% | ⚠️ `6` | `10` blk | ✅ | ✅ | `87.3 / 110.5 ms` | `https://worldchain-mainnet.g.alchemy.com/public` |
| **dRPC** | ❌ Down | - | - | - | - | - | `https://worldchain.drpc.org` (eth_getBlockByNumber failed on all sampl) |

### Soneium (`chainId: 1868`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `141.3 / 158.5 ms` | `https://api.blockvectra.com/v1/soneium_mainnet/public` |
| **Soneium Official** | ✅ 100% | ⚠️ `6` | `1,000` blk | ✅ | ✅ | `132.5 / 143.8 ms` | `https://rpc.soneium.org` |
| **dRPC** | ✅ 100% | ⚠️ `6` | `100` blk | ✅ | ❌ | `264.3 / 347.7 ms` | `https://soneium.drpc.org` |

### Ink (`chainId: 57073`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `146.8 / 167.6 ms` | `https://api.blockvectra.com/v1/ink_mainnet/public` |
| **Ink Official** | ✅ 100% | ⚠️ `13` | `100` blk | ✅ | ✅ | `340.3 / 433.0 ms` | `https://rpc-gel.inkonchain.com` |
| **dRPC** | ✅ 100% | ⚠️ `13` | `100` blk | ✅ | ❌ | `132.7 / 412.0 ms` | `https://ink.drpc.org` |

### Robinhood Chain (`chainId: 4663`)

| Provider | Status | Head Lag | `eth_getLogs` Cap | CORS | Batch 10 | p50 / p95 | Endpoint |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BlockVectra** | ✅ 100% | `0` | `100` blk (addr) | ✅ | ✅ | `146.7 / 394.3 ms` | `https://api.blockvectra.com/v1/robinhood_mainnet/public` |
| **Robinhood Official** | ✅ 100% | ⚠️ `41` | `1` blk | ✅ | ✅ | `39.4 / 40.9 ms` | `https://rpc.mainnet.chain.robinhood.com` |
