# Hacker News API: 7 endpoints with pricing and code examples

Call 7 Hacker News endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`hacker-news/ask-stories`](../models/hacker-news/ask-stories.md) | List the newest Ask HN submissions from Hacker News with engagement metrics and author details. | $0.00625 per run in this example (actual price may vary) |
| [`hacker-news/front-page`](../models/hacker-news/front-page.md) | List the stories currently ranked on the Hacker News front page along with their scores, submission URLs, and comment counts. Accepts an… | $0.008166 per run in this example (actual price may vary) |
| [`hacker-news/profile`](../models/hacker-news/profile.md) | Get a Hacker News user's public profile by username - karma, bio, and account details as clean JSON. | variable (reference: $0.0015) |
| [`hacker-news/search`](../models/hacker-news/search.md) | Search Hacker News by keyword - matching stories with title, link, author, points, and comment count as clean JSON. | variable (reference: $0.0015) |
| [`hacker-news/show-stories`](../models/hacker-news/show-stories.md) | List the newest Show HN posts on Hacker News with ranks, vote counts, links, and submission details using cursor-based pagination. | $0.00625 per run in this example (actual price may vary) |
| [`hacker-news/story`](../models/hacker-news/story.md) | Get a Hacker News story by id - title, link, author, points, and comment count as clean JSON. | variable (reference: $0.0015) |
| [`hacker-news/story-comments`](../models/hacker-news/story-comments.md) | List the comments on a Hacker News story by id - text, author, and timestamp as clean JSON. | variable (reference: $0.0015) |

## Quick start

[Preview `hacker-news/ask-stories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hacker-news%2Fask-stories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hacker-news/ask-stories"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
