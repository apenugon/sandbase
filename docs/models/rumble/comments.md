# Rumble Video Comments API: pricing, parameters and code examples

`rumble/comments` · data API · Rumble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/rumble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rumble%2Fcomments#inspect)

**Price:** from $0.002084 per run, depending on parameters · **Modes:** sync

List comments and replies for a specific Rumble video URL. Returns author profiles, interaction counts, timestamps, and full comment text.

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
  -d '{"model": "rumble/comments", "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rumble/comments', {'url': 'https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("rumble/comments", {
  "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "rumble/comments", sandbase.Params{
	"url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html",
})
```

Same call via the path form: `POST /v1/api/rumble/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint extracts user comments and replies directly from a Rumble video detail page. It requires a target video URL and supports an optional limit parameter to cap the number of returned items. The response provides structured data including author details, timestamps, and engagement metrics.

### Use cases

- Analyze audience sentiment and community feedback on specific Rumble videos.
- Track engagement metrics such as like counts and comment scores over time.
- Extract discussions to support content moderation and brand safety monitoring.
- Identify verified accounts and active community members participating in video discussions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rumble/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment search. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 7,
  "platform": "rumble",
  "results": [
    {
      "author_name": "TiltedWragg",
      "author_username": "TiltedWragg",
      "author_verified": false,
      "dislike_count": 0,
      "id": 623768874,
      "is_pinned": false,
      "is_reply": false,
      "like_count": 0,
      "platform": "rumble",
      "posted_at": "2026-12-17T22:37:04+00:00",
      "score": 0,
      "text": "Inman, you're awsome. Perfect tone, never has to over do it. Consistent in your uniqueness. Thanks for cheering the planet up, in so many ways."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of comment records returned in the response. |
| `results[].id` | Unique numerical identifier for the comment. |
| `results[].author_username` | Handle of the user who posted the comment. |
| `results[].author_verified` | Indicates whether the comment author has a verified badge. |
| `results[].is_reply` | Indicates whether the comment is a reply to another comment. |
| `results[].like_count` | Number of likes the comment has received. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the comment appeared. |
| `results[].text` | Full plain text content of the comment. |

### Notes

- Supply a complete Rumble video URL in the url parameter.
- The limit parameter must be an integer of 1 or greater and trims the response to at most that number of entries.
- The results array includes both top-level comments and nested replies parsed from the video detail page.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rumble/comments.json`](../../../catalog/models/rumble/comments.json) · Store page: https://www.sandbase.ai/model/rumble/comments
