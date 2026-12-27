# CoinMarketCap API: 1 endpoints with pricing and code examples

Call 1 CoinMarketCap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`coinmarketcap/listings`](../models/coinmarketcap/listings.md) | List the top cryptocurrencies ranked by CoinMarketCap with their current prices, market capitalization, and trading metrics. Accepts an… | about $0.054 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinmarketcap/listings", "limit": 5}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
