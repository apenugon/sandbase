# Threads Lightweight Post Details API: pricing, parameters and code examples

`threads/web/post-detail-v3` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fpost-detail-v3#inspect)

**Price:** $0.002 per call · **Modes:** sync

Get core text content and engagement metrics for a Threads post using its full URL. Returns flat fields including like, reply, repost, and quote counts without nested media.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/post-detail-v3", "url": "https://www.threads.com/@zuck/post/DPVUglOjOUu"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/post-detail-v3', {'url': 'https://www.threads.com/@zuck/post/DPVUglOjOUu'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("threads/web/post-detail-v3", {
  "url": "https://www.threads.com/@zuck/post/DPVUglOjOUu"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "threads/web/post-detail-v3", sandbase.Params{
	"url": "https://www.threads.com/@zuck/post/DPVUglOjOUu",
})
```

Same call via the path form: `POST /v1/api/threads/web/post-detail-v3` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Post URL  |

## Details

This endpoint returns a compact set of post attributes and interaction statistics from Threads. It requires a full post URL and returns engagement counts alongside basic metadata like the author handle and text body. Use this endpoint when high-volume metric retrieval is needed without media payloads or nested reply trees.

### Use cases

- Track interaction numbers over time for specific brand posts.
- Monitor engagement totals across competitor accounts without loading media files.
- Retrieve post text and author details for text-based sentiment analysis.
- Audit public like, reply, and repost ratios on targeted Threads links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/post-detail-v3" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.threads.com/@zuck/post/DPVUglOjOUu"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Post URL |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "post": {
    "code": "DPVUglOjOUu",
    "id": "3734981665899734318",
    "like_count": 139800,
    "quote_count": 595,
    "reply_count": 10060,
    "repost_count": 10945,
    "taken_at": 1759464532,
    "text": "I can’t tell you how proud I am to share this with you, an album that just feels so right. A forever thank you goes out to my mentors and friends Max and She...",
    "url": "https://www.threads.com/@taylorswift/post/DPVUglOjOUu",
    "username": "taylorswift",
    "view_count": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `post.id` | Unique numerical identifier of the post. |
| `post.code` | Alphanumeric short code identifying the post in its URL. |
| `post.username` | Username handle of the account that shared the post. |
| `post.text` | Full text body of the post. |
| `post.taken_at` | Unix timestamp in seconds recording when the post was shared. |
| `post.like_count` | Total number of likes on the post. |
| `post.reply_count` | Total number of replies to the post. |
| `post.repost_count` | Total number of reposts. |
| `post.quote_count` | Total number of quote posts. |
| `post.view_count` | Total view count for the post, or null if not available. |

### Notes

- Requires a complete web URL in the format https://www.threads.com/@username/post/code.
- Returns a single flat post object without media links, author profile details, or nested replies.
- Fields like view_count return null when interaction tracking is unavailable for the post.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/web/post-detail-v3.json`](../../../../catalog/models/threads/web/post-detail-v3.json) · Store page: https://www.sandbase.ai/model/threads/web/post-detail-v3
