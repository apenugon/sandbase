# Rumble API: 6 endpoints with pricing and code examples

Call 6 Rumble endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`rumble/comments`](../models/rumble/comments.md) | List comments and replies for a specific Rumble video URL. Returns author profiles, interaction counts, timestamps, and full comment text. | from $0.002084 per run, depending on parameters |
| [`rumble/profile`](../models/rumble/profile.md) | Fetch channel metadata, user profile metrics, or video details using a direct Rumble URL. | from $0.002084 per run, depending on parameters |
| [`rumble/search`](../models/rumble/search.md) | Search Rumble for videos matching a keyword query. Returns video metadata, author details, engagement counts, and media URLs. | from $0.002084 to $0.006252 per run, depending on parameters |
| [`rumble/trending`](../models/rumble/trending.md) | List trending videos on Rumble filtered by time period and sorted by engagement metrics. | from $0.002084 to $0.006252 per run, depending on parameters |
| [`rumble/user-posts`](../models/rumble/user-posts.md) | List video posts and engagement metrics from a specified Rumble channel URL. | from $0.002084 to $0.01042 per run, depending on parameters |
| [`rumble/video`](../models/rumble/video.md) | Look up comprehensive metadata, engagement stats, and uploader details for a specific Rumble video using its web address. | from $0.002084 per run, depending on parameters |

## Quick start

[Preview `rumble/comments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rumble%2Fcomments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/comments", "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
