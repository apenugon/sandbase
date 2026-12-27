# Dewu API: 1 endpoints with pricing and code examples

Call 1 Dewu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`dewu/product-summary`](../models/dewu/product-summary.md) | Look up overall product price summaries for items on Dewu using an SPU identifier, product URL, or share link. | from $0.008334 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dewu/product-summary", "url": "1361813"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
