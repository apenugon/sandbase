# Threads Posts in Bulk API: pricing, parameters and code examples

`threads/posts-batch` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fposts-batch#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get post details, engagement counts, author metadata, and media links for multiple Threads posts using a list of post URLs.

## Pricing

- Depends on parameters (`params.urls`).

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.max(1.0, len(params.urls ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fposts-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fposts-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/posts-batch", "urls": ["https://www.threads.com/@zuck/post/DfaNgswkQPG"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/posts-batch', {'urls': ['https://www.threads.com/@zuck/post/DfaNgswkQPG']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/posts-batch", {
  "urls": [
    "https://www.threads.com/@zuck/post/DfaNgswkQPG"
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
	result, err := c.Run(ctx, "threads/posts-batch", sandbase.Params{
		"urls": []any{"https://www.threads.com/@zuck/post/DfaNgswkQPG"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/posts-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `urls` | array | yes | Threads post links for posts_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Record each link as for post_detail. List each post once. A request with an unrecognized entry, a duplicate…  |
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |

## Details

This endpoint retrieves metadata, interaction statistics, author profiles, and attached media for multiple Threads posts in a single request. It requires an array of Threads post URLs and accepts an optional row limit. Responses return text content, timestamps, view counts, and direct links to images or videos.

### Use cases

- Collect interaction statistics such as likes, reposts, and comments across several Threads posts simultaneously.
- Extract attached image and video links from a list of Threads URLs for content archiving.
- Monitor author follower counts and verification status across multiple creator posts.
- Inspect topic categorization and thread structure data for specified Threads posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/posts-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.threads.com/@zuck/post/DfaNgswkQPG"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `urls` | array<string> | Yes | Threads post links for posts_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Record each link as for post_detail. List each post once. A request with an unrecognized entry, a duplicate or more than 20 entries is rejected with a 422. Billed per post; posts not found are listed in missed. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "posts_batch",
  "count": 1,
  "platform": "threads",
  "results": [
    {
      "author_avatar_url": "https://scontent.cdninstagram.com/v/t51.82787-19/825322135_17989325280103224_1252773933700107438_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=107&ig_cache_key=GJdq...",
      "author_badge": {
        "type": "MEMBER"
      },
      "author_follower_count": 6510279,
      "author_id": "63055343223",
      "author_is_private": false,
      "author_is_verified": true,
      "author_name": "Mark Zuckerberg",
      "author_username": "zuck",
      "code": "DfaNgswkQPG",
      "comment_count": 585,
      "counts_hidden": false,
      "fediverse_like_count": 0,
      "fediverse_reply_count": 0,
      "id": "4024588638696309702",
      "image_count": 2,
      "image_urls": [
        "https://scontent.cdninstagram.com/v/t51.82787-15/885671063_17996255874103224_4387771183586852277_n.webp?_nc_cat=100&ig_cache_key=NDAyNDU4ODE5NDc1Nzg2NjY4MQ%3..."
      ],
      "input": "https://www.threads.com/@zuck/post/DfaNgswkQPG",
      "is_edited": false,
      "is_federated": true,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "language": "en",
      "like_count": 2716,
      "media": [
        {
          "alt_text": "Photo by Mark Zuckerberg on November 06, 2026. May be an image of grill, pork and text.",
          "height": 2048,
          "type": "image",
          "url": "https://scontent.cdninstagram.com/v/t51.82787-15/885671063_17996255874103224_4387771183586852277_n.webp?_nc_cat=100&ig_cache_key=NDAyNDU4ODE5NDc1Nzg2NjY4MQ%3...",
          "width": 1639
        }
      ],
      "media_type": "carousel",
      "media_url": "https://scontent.cdninstagram.com/o1/v/t16/f2/m84/AQNSqsRJ_lsT8oJHCaTlZHIaksG19beD-59EBfSVWMK9vHYgnqkikjqiwzuM-MA7rlgdKqq9JjAD2uU0OAY6pu-HmjoSllcdJGT9b70.mp4...",
      "platform": "threads",
      "posted_at": "2026-11-06T18:06:14+00:00",
      "quote_count": 33,
      "reply_control": "everyone",
      "repost_count": 119,
      "share_count": 139,
      "text": "Using our new spaces feature on Muse to build a tool for my smoker. Give Muse a prompt and it can help build whatever you want to keep track of.\n\nThe Pit Vip...",
      "thread_id": "18225323479352064",
      "thread_length": 1,
      "thread_position": 1,
      "topic": "techthreads",
      "topic_emoji": "🤖"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the post. |
| `results[].author_username` | Account username of the post author. |
| `results[].text` | Full text body of the post. |
| `results[].like_count` | Total number of likes on the post. |
| `results[].comment_count` | Total number of comments left on the post. |
| `results[].media[].url` | Direct URL to an attached image or video asset. |
| `results[].posted_at` | Timestamp indicating when the post appeared, formatted in ISO 8601. |
| `results[].view_count` | Total view count recorded for the post. |

### Notes

- The urls parameter requires an array containing up to 20 post links; duplicates or lists exceeding 20 entries trigger a 422 error.
- Set limit to an integer of 1 or greater to control the maximum number of items returned.
- Posts that cannot be found appear in the missed list.

### Pricing

$0.001 per item in `urls`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/posts-batch.json`](../../../catalog/models/threads/posts-batch.json) · Store page: https://www.sandbase.ai/model/threads/posts-batch
