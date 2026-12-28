# Lobsters API: 9 endpoints with pricing and code examples

Call 9 Lobsters endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`lobsters/active-stories`](../models/lobsters/active-stories.md) | List active stories from Lobsters sorted by recent comments. Accepts an optional pagination token to retrieve subsequent pages. | from $0.045 per run, depending on parameters |
| [`lobsters/comments`](../models/lobsters/comments.md) | Get all comments from a Lobsters story in page order using a story URL or short code. | from $0.001188 per run, depending on parameters |
| [`lobsters/domain-stories`](../models/lobsters/domain-stories.md) | List Lobsters stories linking to a specific web domain, ordered from newest to oldest. | from $0.045 per run, depending on parameters |
| [`lobsters/latest-posts`](../models/lobsters/latest-posts.md) | List recent story submissions from the Lobsters newest feed in chronological site order using optional pagination tokens. | from $0.001188 per run, depending on parameters |
| [`lobsters/post-detail`](../models/lobsters/post-detail.md) | Get metadata, scores, tags, and external links for a single Lobsters story using its URL or short code. | from $0.001188 per run, depending on parameters |
| [`lobsters/profile`](../models/lobsters/profile.md) | Get public profile information for a Lobsters user using their username or profile URL. | from $0.001188 per run, depending on parameters |
| [`lobsters/tag-posts`](../models/lobsters/tag-posts.md) | List stories from Lobsters assigned to a specific tag in site display order. Requires a tag name and supports pagination tokens for… | from $0.001188 per run, depending on parameters |
| [`lobsters/tags`](../models/lobsters/tags.md) | List all topic tags on Lobsters with metadata including descriptions, categories, and permission flags. An optional limit parameter… | from $0.0045 per run, depending on parameters |
| [`lobsters/trending`](../models/lobsters/trending.md) | List hot stories from the Lobsters front page in current site order using an optional pagination token. | from $0.001188 per run, depending on parameters |

## Quick start

[Preview `lobsters/active-stories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lobsters%2Factive-stories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/active-stories"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
