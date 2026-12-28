# Threads Recommended Feed API: pricing, parameters and code examples

`threads/feed` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ffeed#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve recommended posts from the Threads feed with engagement metrics, author details, and attached media assets.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffeed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffeed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/feed", {});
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
	result, err := c.Run(ctx, "threads/feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last…  |

## Details

This endpoint returns a feed of recommended posts from Threads, including post text, media files, and interaction counts. It accepts an optional pagination token to browse through sequential pages of results.

### Use cases

- Monitor trending topics and viral discussions across Threads.
- Track public audience engagement metrics across diverse media types.
- Collect post content and associated media for trend analysis.
- Ingest algorithmic feed data to study platform content recommendations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last 24 hours; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "feed",
  "count": 10,
  "next_page_token": "pt1.9F6YXmhATfQ5w406eHp5u-B3fLjb3k3R_MTBKtjm0RtMU4_2j8gyi6QBULd1lriZ5emMmdOCuvzr5M3G2uKjHwtPIyu8Upd51ElKE9TFWPvgZvjGtQ7C3DxnGuxXMRYkT9RGm67qFc587tS8Xuj8qzl0l...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "author_avatar_url": "https://scontent.cdninstagram.com/v/t51.82787-19/608817940_17937703290130743_6681169354887503243_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=110&ig_cache_key=GBTT...",
      "author_id": "64032026742",
      "author_is_private": false,
      "author_is_verified": false,
      "author_name": "僑0",
      "author_username": "qiao._.o",
      "code": "DhaRYEZD8Pe",
      "comment_count": 11,
      "counts_hidden": false,
      "id": "4060634434801484766",
      "image_count": 6,
      "image_urls": [
        "https://scontent.cdninstagram.com/v/t51.82787-15/960752673_17990844309130743_3163572853839552761_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=107&ig_cache_key=NDA2MDYzN..."
      ],
      "is_edited": false,
      "is_federated": false,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "language": "zh_TW",
      "like_count": 4707,
      "media": [
        {
          "duration_seconds": 12.1,
          "has_audio": true,
          "height": 720,
          "thumbnail_url": "https://scontent.cdninstagram.com/v/t51.71878-15/972472811_1740749794066411_7947962832140193788_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=107&ig_cache_key=NDA2MDYzND...",
          "type": "video",
          "url": "https://scontent.cdninstagram.com/o1/v/t16/f2/m84/AQPztQO8Hg2CL5CAHMan58YFaQnkBlYeZWe0m_c0L_kRhd9--s3O1lGhdNSMPNOlRu-JQYE5s9iV8uggRe3hgypzpIvfoaVJySsq11o.mp4...",
          "width": 1280
        }
      ],
      "media_type": "carousel",
      "media_url": "https://scontent.cdninstagram.com/o1/v/t16/f2/m84/AQPztQO8Hg2CL5CAHMan58YFaQnkBlYeZWe0m_c0L_kRhd9--s3O1lGhdNSMPNOlRu-JQYE5s9iV8uggRe3hgypzpIvfoaVJySsq11o.mp4...",
      "platform": "threads",
      "posted_at": "2026-12-26T11:42:47+00:00",
      "quote_count": 1,
      "reply_control": "everyone",
      "repost_count": 57,
      "share_count": 448,
      "text": "爬了十個小時…（眠月線太好拍了 😭\n回程還起霧 超漂亮",
      "thread_id": "18153392776500016",
      "thread_length": 1,
      "thread_position": 1,
      "topic": "眠月線",
      "topic_id": "18400210207018258",
      "topic_is_community": false,
      "topic_name": "眠月線",
      "url": "https://www.threads.com/@qiao._.o/post/DhaRYEZD8Pe",
      "video_count": 3,
      "video_duration_seconds": 12.1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string used to retrieve the subsequent page of feed results. |
| `pagination.has_more` | Boolean indicator of whether additional posts are available beyond the current page. |
| `results[].id` | Unique numeric identifier for the post. |
| `results[].text` | Text content of the post. |
| `results[].author_username` | Handle of the user who made the post. |
| `results[].like_count` | Total number of likes recorded for the post. |
| `results[].media_type` | Format of the attached content, such as carousel, video, or text. |
| `results[].media[].url` | Direct URL to access the post's video or image file. |
| `results[].posted_at` | Timestamp indicating when the post was made, in ISO 8601 format. |

### Notes

- Omit the page_token parameter on the first call, then pass the returned next_page_token value to retrieve subsequent pages.
- Each page yields up to 10 posts, and tokens remain valid for 24 hours.
- Author follower counts are not provided directly in this response; author_username must be passed to threads.profile to retrieve follower metrics.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/feed.json`](../../../catalog/models/threads/feed.json) · Store page: https://www.sandbase.ai/model/threads/feed
