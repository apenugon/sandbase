# Gab Post Details API: pricing, parameters and code examples

`gab/post` · data API · Gab · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/gab.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gab%2Fpost#inspect)

**Price:** from $0.002084 per run, depending on parameters · **Modes:** sync

Get content, author information, media links, and engagement counts for an individual Gab post using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gab/post", "url": "https://gab.com/a/posts/116982017666460565"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gab/post', {'url': 'https://gab.com/a/posts/116982017666460565'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("gab/post", {
  "url": "https://gab.com/a/posts/116982017666460565"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "gab/post", sandbase.Params{
	"url": "https://gab.com/a/posts/116982017666460565",
})
```

Same call via the path form: `POST /v1/api/gab/post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The full URL of one Gab post, including its account path and post ID.  |

## Details

This endpoint returns detailed data for a single Gab post. It provides text content, attached media, author usernames, timestamps, and interaction statistics. Requests require the complete post URL.

### Use cases

- Track engagement counts such as likes, reposts, and replies for specific Gab posts.
- Archive post text and media attachments for recordkeeping and compliance.
- Extract author metadata and timestamps for social media research.
- Inspect individual posts linked from external platforms or web monitoring feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gab/post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://gab.com/a/posts/116982017666460565"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The full URL of one Gab post, including its account path and post ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post",
  "platform": "gab",
  "results": {
    "author_name": "Andrew Torba ✝️",
    "author_username": "a",
    "id": "116982017666460565",
    "like_count": 133,
    "media_urls": [
      "https://m3.gab.com/media_attachments/a1/f3/9f/a1f39f58a07a986c616aaea20cddeff2.jpg"
    ],
    "platform": "gab",
    "posted_at": "2026-07-25T18:25:31.686000+00:00",
    "reply_count": 12,
    "repost_count": 28,
    "text": "In the desktop web version of\nhttps://\ngab.ai\nyou can now edit docs, presentations, and spreadsheets with Gab AI right in the browser.",
    "url": "https://gab.com/a/posts/116982017666460565"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier for the post. |
| `results.author_name` | Display name of the account that posted the message. |
| `results.author_username` | Handle or username of the post author. |
| `results.text` | Raw text content of the post. |
| `results.posted_at` | Timestamp marking when the post was shared in ISO 8601 format. |
| `results.like_count` | Total number of likes on the post. |
| `results.repost_count` | Total number of reposts for the post. |
| `results.reply_count` | Total number of replies made to the post. |
| `results.media_urls[]` | Direct URL pointing to an attached media file. |

### Notes

- The input URL must include the full path with both the user handle and the post ID.
- Engagement statistics reflect counts at the moment of retrieval.
- The media list will be empty if the post contains only plain text.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gab/post.json`](../../../catalog/models/gab/post.json) · Store page: https://www.sandbase.ai/model/gab/post
