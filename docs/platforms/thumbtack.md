# Thumbtack API: 2 endpoints with pricing and code examples

Call 2 Thumbtack endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`thumbtack/reviews`](../models/thumbtack/reviews.md) | List customer reviews for a specific professional service on Thumbtack using its service ID. Filter and sort feedback by ratings,… | $0.01 per call |
| [`thumbtack/search`](../models/thumbtack/search.md) | Search for local service professionals and businesses on Thumbtack by service keyword and ZIP Code. Returns matching vendor listings with… | $0.01 per call |

## Quick start

[Preview `thumbtack/reviews` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=thumbtack%2Freviews) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thumbtack/reviews", "service_id": "433261079401029632", "category_id": "13547107"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
