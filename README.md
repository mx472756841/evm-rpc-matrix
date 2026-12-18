# evm-rpc-bench

Zero-dependency, reproducible public EVM JSON-RPC benchmark and diagnostic CLI.

- **Daily automated benchmark report:** see [`BENCHMARK.md`](./BENCHMARK.md) and machine-readable [`results/latest.json`](./results/latest.json)
- **Single-endpoint diagnostic CLI:** test any public or keyed EVM RPC URL locally in seconds

## Quick Start

Requires Python 3.9+ (standard library only, no `pip install` needed).

### Diagnose a single RPC endpoint
```bash
python3 doctor.py --rpc https://mainnet.base.org --contract 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913
```

Output includes:
- `p50 / p95` latency and success rate (`eth_getBlockByNumber`)
- Browser CORS support (`Access-Control-Allow-Origin`)
- JSON-RPC 10-call batch support
- Real `eth_getLogs` max block range (with contract address and wildcard)
- `eth_simulateV1` availability

### Run the full multi-chain benchmark locally
```bash
python3 bench.py
```

## Contributing
Pull requests to add chains, update public RPC endpoints, or improve probing methodology in `chains.json` are welcome.

## License
MIT
