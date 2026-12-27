# Baidu Hot Search API: 1 endpoints with pricing and code examples

Call 1 Baidu Hot Search endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`baidu-hot-search/trending`](../models/baidu-hot-search/trending.md) | Get real-time search rankings, heat scores, brief summaries, and URLs from Baidu trending boards based on the selected category. | from $0.015895 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu-hot-search/trending"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
