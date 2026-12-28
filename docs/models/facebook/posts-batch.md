# Facebook Posts in Bulk API: pricing, parameters and code examples

`facebook/posts-batch` · data API · Facebook · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/facebook.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=facebook%2Fposts-batch#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve content, author details, and engagement metrics for multiple Facebook posts using an array of post links.

## Pricing

- Depends on parameters (`params.urls`).

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.max(1.0, len(params.urls ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=facebook%2Fposts-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=facebook%2Fposts-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "facebook/posts-batch", "urls": ["https://www.facebook.com/natgeo/posts/pfbid0HU3KcPLayjw7oP31PnVBx5wVtyfxCnzgjhZjBY9ZZKkS5uZV1Ri9StyRJ5NxerQPl"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('facebook/posts-batch', {'urls': ['https://www.facebook.com/natgeo/posts/pfbid0HU3KcPLayjw7oP31PnVBx5wVtyfxCnzgjhZjBY9ZZKkS5uZV1Ri9StyRJ5NxerQPl']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("facebook/posts-batch", {
  "urls": [
    "https://www.facebook.com/natgeo/posts/pfbid0HU3KcPLayjw7oP31PnVBx5wVtyfxCnzgjhZjBY9ZZKkS5uZV1Ri9StyRJ5NxerQPl"
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "facebook/posts-batch", sandbase.Params{
		"urls": []any{"https://www.facebook.com/natgeo/posts/pfbid0HU3KcPLayjw7oP31PnVBx5wVtyfxCnzgjhZjBY9ZZKkS5uZV1Ri9StyRJ5NxerQPl"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/facebook/posts-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `urls` | array | yes | Facebook post links for posts_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Each entry is the link to one post: /posts/, /permalink/, /reel/, /videos/, /watch/?v=, /photo and /share/…  |
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |

## Details

This endpoint returns metadata, text content, author profiles, and engagement metrics for public Facebook posts. You provide an array of up to 20 post URLs, including standard posts, reels, videos, photos, or mobile links. The response provides comment numbers, share counts, timestamps, and reaction breakdowns for each found entry.

### Use cases

- Track engagement metrics like likes, shares, and comments across specific campaign posts.
- Collect post text and author metadata for archival and sentiment analysis.
- Inspect reaction breakdowns to evaluate public response across emotions like love, haha, and wow.
- Monitor multiple video, reel, or photo URLs in batches to gather current interaction counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/facebook/posts-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.facebook.com/natgeo/posts/pfbid0HU3KcPLayjw7oP31PnVBx5wVtyfxCnzgjhZjBY9ZZKkS5uZV1Ri9StyRJ5NxerQPl"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `urls` | array<string> | Yes | Facebook post links for posts_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Each entry is the link to one post: /posts/, /permalink/, /reel/, /videos/, /watch/?v=, /photo and /share/ links all work, as do m.facebook.com and fb.watch short links. Page, group home and Ad Library links are not posts. List each post once. A request with an unrecognized entry, a duplicate or more than 20 entries is rejected with a 422. Billed per post; posts not found (deleted, visible to friends only, wrong link) are listed in missed. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "posts_batch",
  "count": 1,
  "platform": "facebook",
  "results": [
    {
      "audience_type": "public",
      "author_avatar_url": "https://scontent-lga3-3.xx.fbcdn.net/v/t39.30808-1/475979419_1182307929933302_8257114326919725462_n.jpg?stp=cp0_dst-jpg_tt6&cstp=mx400x400&ctp=s50x50&_nc_cat...",
      "author_id": "100044623170418",
      "author_name": "National Geographic",
      "author_url": "https://www.facebook.com/natgeo",
      "author_username": "natgeo",
      "comment_count": 398,
      "id": "1724864702344286",
      "input": "https://www.facebook.com/natgeo/posts/pfbid0HU3KcPLayjw7oP31PnVBx5wVtyfxCnzgjhZjBY9ZZKkS5uZV1Ri9StyRJ5NxerQPl",
      "is_paid_partnership": false,
      "like_count": 259,
      "platform": "facebook",
      "posted_at": "2026-11-16T17:10:16+00:00",
      "reactions": {
        "care": 1,
        "haha": 37,
        "like": 204,
        "love": 13,
        "wow": 4
      },
      "share_count": 29,
      "text": "What's the weirdest thing your pet has ever brought home?",
      "url": "https://www.facebook.com/natgeo/posts/pfbid02MByHSrx4Ua14q5amGdMSNg778ByF2T4vAeojJB3UTEDXsgFja7u52GPYNfjkXL6Nl"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the post. |
| `results[].author_name` | Display name of the profile or page that posted the content. |
| `results[].text` | Text caption or message body of the post. |
| `results[].posted_at` | Timestamp of when the post appeared, in ISO 8601 format. |
| `results[].like_count` | Total count of standard likes on the post. |
| `results[].comment_count` | Total count of comments on the post. |
| `results[].share_count` | Total count of shares for the post. |
| `results[].reactions.haha` | Total count of haha reactions on the post. |

### Notes

- Accepts an array of up to 20 post URLs per request; requests with duplicates, unrecognized formats, or more than 20 entries return a 422 error.
- Supported URL types include /posts/, /permalink/, /reel/, /videos/, /watch/?v=, /photo, /share/, m.facebook.com, and fb.watch short links.
- Links pointing to page homes, group timelines, or Ad Library pages are not accepted.

### Pricing

$0.002084 per item in `urls`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/facebook/posts-batch.json`](../../../catalog/models/facebook/posts-batch.json) · Store page: https://www.sandbase.ai/model/facebook/posts-batch
