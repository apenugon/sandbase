# Discourse API: 3 endpoints with pricing and code examples

Call 3 Discourse endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`discourse/latest-topics`](../models/discourse/latest-topics.md) | List the latest active public topics from developer and AI Discourse forums with engagement metrics and category tags. Accepts an optional… | from $0.014395 per run, depending on parameters |
| [`discourse/search-posts`](../models/discourse/search-posts.md) | Search public forum posts and replies across supported Discourse communities using full-text keywords. | from $0.013209 per run, depending on parameters |
| [`discourse/topic-detail`](../models/discourse/topic-detail.md) | Get posts and thread metrics from a forum topic using a topic URL or numeric topic identifier. | from $0.005041 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discourse/latest-topics"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
