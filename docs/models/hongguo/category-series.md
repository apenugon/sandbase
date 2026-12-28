# Hongguo Short Drama Series by Category API: pricing, parameters and code examples

`hongguo/category-series` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fcategory-series#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List Hongguo short drama series filtered by genre, production type, target audience, and release window. Returns series metadata, popularity heat scores, ratings, and cast members.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcategory-series#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcategory-series#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/category-series"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/category-series', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/category-series", {});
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
	result, err := c.Run(ctx, "hongguo/category-series", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/category-series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: hot (hottest first, the default) or latest (newest first).  |
| `audience` | string |  | Audience: male or female; everyone when left out.  |
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |
| `category_id` | string |  | Optional genre: an id from categories, such as urban, or the genre's Chinese name.  |
| `series_type` | string |  | Which kind: real (live-action), comic (animated) or ai (AI-made); all three when left out. On category_series it also takes manga and defaults to real.  |
| `released_within` | integer |  | Only series released in the last 7, 14, 30 or 90 days; no limit when left out.  |

## Details

This endpoint returns paginated listings of Hongguo short drama series ordered by popularity or release date. Users can filter results by category, audience demographic, format type, and release recency. Each entry includes series details such as episode counts, bookmark tallies, ratings, and cast credits.

### Use cases

- Track trending live-action and animated short dramas across specific genre categories.
- Identify top-performing actors and roles within recent Hongguo drama releases.
- Filter high-heat short drama series targeted at male or female demographics.
- Monitor drama completions, episode lengths, and licensing numbers across content categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/category-series" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `audience` | string | No | Audience: male or female; everyone when left out. |
| `category_id` | string | No | Optional genre: an id from categories, such as urban, or the genre's Chinese name. |
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |
| `released_within` | integer | No | Only series released in the last 7, 14, 30 or 90 days; no limit when left out. |
| `series_type` | string | No | Which kind: real (live-action), comic (animated) or ai (AI-made); all three when left out. On category_series it also takes manga and defaults to real. |
| `sort` | string | No | Order: hot (hottest first, the default) or latest (newest first). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_series",
  "count": 24,
  "next_page_token": "pt1._OSyeDSybQJDrFSMUKFdwA85YUm53xmqXL2CatotU_d3wymvrmqLc83jAwYMRkn-HvmwKTCIIpviJa2wj9c7Ha5vkUClF_d1N3cseKwKD3se-58trSrVXgXOY2L4J-0IDrbdcl7U5wG1w0_vmu-jFYtqV...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "bookmark_count": 220000,
      "bookmark_count_estimated": true,
      "cast": [
        {
          "avatar_url": "https://p3-novel-sign.byteimg.com/novel-pic/2f7dc302681e60c4e10a35e0f9508585~tplv-resize:200:0.image?lk3s=253f70db&x-expires=1806135447&x-signature=RjSMRuzYJ...",
          "id": "7377326086306157849",
          "name": "潘子剑",
          "role": "徐牧"
        }
      ],
      "collected_at": "2026-12-27T08:40:14+00:00",
      "cover_url": "https://p3-novel.byteimg.com/novel-pic/832d4b4b81659f2f5f288e9d5b0246b3~tplv-shrink:640:0.image",
      "description": "大纪乱世，群雄并起。一介布衣徐牧，用自己的知识把白鹭一郡打理得风生水起。可树大招风，一纸封王令书，逼得他不得不踏入蜀州这盘更大的棋局。乱世博弈，步步惊心，徐牧只想护住身后的人，却一步步被推向了天下的中心。",
      "episode_count": 99,
      "hot_score": 61736432,
      "hot_score_label": "6173万热度",
      "id": "7722809479158320153",
      "is_finished": true,
      "is_paid": false,
      "like_count": 285000,
      "like_count_estimated": true,
      "platform": "hongguo",
      "rank": 1,
      "rating": 9.1,
      "rating_scale": 10,
      "status_label": "全99集",
      "tags": [
        "古装"
      ],
      "title": "一品布衣5：入蜀篇",
      "url": "https://hongguoduanju.com/detail?series_id=7722809479158320153"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque cursor string required to fetch the subsequent page of series. |
| `results[].id` | Unique platform identifier for the short drama series. |
| `results[].title` | Title of the short drama series. |
| `results[].hot_score` | Platform heat index indicating overall series popularity. |
| `results[].rating` | Audience review score evaluated out of 10. |
| `results[].bookmark_count` | Integer count of users who saved the series, estimated when rounded by the platform. |
| `results[].episode_count` | Total number of episodes released in the series. |
| `results[].cast[].name` | Name of an actor or performer credited in the drama. |
| `results[].cast[].role` | Character name played by the cast member. |
| `results[].license_no` | Official micro-drama broadcast registration or filing number. |

### Notes

- Results return up to 24 series per page, with a hard platform ceiling of 800 total series per filter combination.
- For pagination, pass next_page_token back as the page_token query parameter without altering other filters.
- When display counts are rounded on the platform, fields like bookmark_count_estimated are marked true and raw text is preserved in corresponding *_label fields.
- To discover series beyond the 800-item cutoff, narrow the query using category_id, audience, or released_within.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/category-series.json`](../../../catalog/models/hongguo/category-series.json) · Store page: https://www.sandbase.ai/model/hongguo/category-series
