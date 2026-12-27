# SHEIN API: 2 endpoints with pricing and code examples

Call 2 SHEIN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`shein/product`](../models/shein/product.md) | Look up comprehensive product details for a SHEIN US catalog item using its product ID. Get pricing, stock counts, size variants,… | about $0.0048 per call |
| [`shein/search`](../models/shein/search.md) | Search the SHEIN US catalog by keyword to retrieve product listings with prices, stock status, ratings, and image links. | about $0.0048 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shein/product", "productId": "462679564"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
