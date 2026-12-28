# Bilibili Category Videos API: pricing, parameters and code examples

`bilibili/category-videos` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fcategory-videos#inspect)

**Price:** $0.020562 per run in this example (actual price may vary) · **Modes:** sync

List videos from a specified Bilibili sub-category filtered by date range and sort order.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.020562 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.020562)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fcategory-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fcategory-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/category-videos", "category_id": 138}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/category-videos', {'category_id': 138})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/category-videos", {
  "category_id": 138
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
	result, err := c.Run(ctx, "bilibili/category-videos", sandbase.Params{
		"category_id": 138,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/category-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | most_viewed (default), newest, most_favorited, most_danmaku or most_commented. Keep it the same on every page.  |
| `since` | string |  | First post date, YYYY-MM-DD in Beijing time, inclusive. With since alone the range runs to today. A range of more than 90 days returns 422.  |
| `until` | string |  | Last post date, YYYY-MM-DD in Beijing time, inclusive. With until alone the range starts 6 days earlier; with neither date you get the last 7 days.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 50 videos per page. Tokens last 24 hours and each page is…  |
| `category_id` | integer | yes | Number of a video sub-category that lists videos. 17 single-player games, 172 mobile games, 21 daily life, 138 comedy, 201 science, 207 finance and business, 95 digital gadgets, 231 computing, 27 animation, 31 song…  |

## Details

This endpoint returns video metadata and engagement statistics for a designated Bilibili sub-category. It requires a sub-category ID and accepts optional date range filters and sorting criteria. Results default to the last seven days in Beijing time and return 50 entries per page.

### Use cases

- Track top-performing content within a specific genre over the past week.
- Compare audience engagement metrics across top videos in a niche.
- Discover newly uploaded videos sorted by comment or danmaku activity.
- Aggregate video lists and creator profiles for category-level trend analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/category-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": 138}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | integer | Yes | Number of a video sub-category that lists videos. 17 single-player games, 172 mobile games, 21 daily life, 138 comedy, 201 science, 207 finance and business, 95 digital gadgets, 231 computing, 27 animation, 31 song covers, 193 music videos, 76 cooking, 157 beauty, 158 outfits, 164 fitness, 249 soccer, 235 basketball, 176 cars, 218 cats, 182 film talk, 254 parenting. Top-level sections and closed ones return 422 with the list of numbers that work. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 50 videos per page. Tokens last 24 hours and each page is one call. |
| `since` | string | No | First post date, YYYY-MM-DD in Beijing time, inclusive. With since alone the range runs to today. A range of more than 90 days returns 422. |
| `sort` | string | No | most_viewed (default), newest, most_favorited, most_danmaku or most_commented. Keep it the same on every page. |
| `until` | string | No | Last post date, YYYY-MM-DD in Beijing time, inclusive. With until alone the range starts 6 days earlier; with neither date you get the last 7 days. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_videos",
  "count": 50,
  "next_page_token": "pt1.gfmIvB5rzpwyD-DBw-vgizYd4YHun18MXGtXGbvBAWrVqdHS7p7Yqpzz-NKe_LCnL2o0CSnWEPVhk2EP34R_H1nqWGkM3XGQ8ohkA2yhxa9IUbzfnYR7p353dw2qaiM-jmiri3RfFYRhNE0gqdaE6OrMc...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "aid": "117828569138103",
      "author_id": "6054967",
      "author_name": "茶咩cc",
      "author_url": "https://space.bilibili.com/6054967",
      "category": "搞笑",
      "category_id": "138",
      "category_video_count": 34384,
      "comment_count": 6727,
      "danmaku_count": 1957,
      "duration_sec": 158,
      "duration_seconds": 158,
      "duration_text": "2:38",
      "favorite_count": 108801,
      "id": "BV1pgUrztETz",
      "platform": "bilibili",
      "posted_at": "2026-12-22T06:44:22+00:00",
      "rank": 1,
      "rank_score": 7593439,
      "thumbnail_url": "https://i0.hdslb.com/bfs/archive/fca0c3ce9b1e0835eb325b02b18212a2d721624c.jpg",
      "title": "根本没有这样的复联😭【复联5平行宇宙】",
      "url": "https://www.bilibili.com/video/BV1pgUrztETz",
      "view_count": 7592985
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique Bilibili string identifier for the video. |
| `results[].title` | Title of the video. |
| `results[].author_name` | Name of the channel or user who posted the video. |
| `results[].view_count` | Total number of views the video has received. |
| `results[].danmaku_count` | Total count of bullet comments on the video. |
| `results[].favorite_count` | Number of times the video has been bookmarked. |
| `results[].posted_at` | UTC timestamp indicating when the video became available. |
| `next_page_token` | Pagination token required to fetch the next batch of 50 results. |

### Notes

- Dates must follow the YYYY-MM-DD format in Beijing time, and spans exceeding 90 days return a 422 status.
- Pagination requires passing next_page_token into page_token while keeping all other query parameters unchanged.
- Selecting top-level or deprecated category IDs returns a 422 error containing allowed identifiers.
- Like counts are omitted from this response and require querying individual video details.

### Pricing

$0.020562 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/category-videos.json`](../../../catalog/models/bilibili/category-videos.json) · Store page: https://www.sandbase.ai/model/bilibili/category-videos
