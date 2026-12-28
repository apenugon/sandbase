# SSPAI API: 4 endpoints with pricing and code examples

Call 4 SSPAI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`sspai/feed`](../models/sspai/feed.md) | List recommended articles from the SSPAI front page with metadata including title, author, summary, and engagement counts. Accepts an… | from $0.012 per run, depending on parameters |
| [`sspai/post-detail`](../models/sspai/post-detail.md) | Retrieve full article text and metadata from SSPAI using an article link or post ID. | from $0.025001 per run, depending on parameters |
| [`sspai/search`](../models/sspai/search.md) | Search SSPAI articles with titles matching a given keyword. Returns up to 20 article summaries per page along with author metadata and… | from $0.045 per run, depending on parameters |
| [`sspai/tag-posts`](../models/sspai/tag-posts.md) | List SSPAI articles filed under a specific tag in reverse chronological order. Accepts a tag name and returns article metadata with… | from $0.045 per run, depending on parameters |

## Quick start

[Preview `sspai/feed` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sspai%2Ffeed) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sspai/feed"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
