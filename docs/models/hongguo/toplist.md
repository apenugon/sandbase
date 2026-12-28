# Hongguo Short Drama Series Charts API: pricing, parameters and code examples

`hongguo/toplist` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Ftoplist#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List top-ranking short drama series across Hongguo leaderboard categories such as hot, prestige, new, and bookmarked dramas.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Ftoplist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Ftoplist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/toplist", "board": "hot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/toplist', {'board': 'hot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/toplist", {
  "board": "hot"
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
	result, err := c.Run(ctx, "hongguo/toplist", sandbase.Params{
		"board": "hot",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/toplist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board` | string | yes | Which chart: hot (now showing, ranked by heat), prestige (ranked by rating), subscribe (series not yet released, ranked by reservations), new (new releases), hot_search (most searched), must_watch (must-watch picks) or…  |
| `exact` | string |  | Pass true for exact counts at the same price; false by default. On search it adds review_count and makes like, bookmark and rating counts exact, taking about 5 to 15 seconds longer. On toplist it makes heat, bookmark,…  |
| `category` | string |  | Optional: keep only real (live-action), comic (animated) or ai (AI-made) dramas on the chart. hot, hot_search and new take all three, must_watch and followed take real and ai, and prestige and subscribe have no…  |
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |

## Details

Retrieve series rankings from Hongguo top 100 leaderboards, including current heat, ratings, bookmarks, and upcoming releases. Requests require a chart identifier and accept optional filters for drama format and exact metric precision. Responses deliver ordered series entries with rankings, engagement totals, and pagination tokens.

### Use cases

- Track top-performing short dramas on Hongguo across various engagement metrics.
- Monitor upcoming releases and reservation numbers from the subscribe leaderboard.
- Analyze format trends by filtering leaderboards for live-action, animated, or AI-generated productions.
- Extract audience engagement metrics such as like counts, bookmark totals, and ratings for competitive benchmarking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/toplist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board": "hot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | Yes | Which chart: hot (now showing, ranked by heat), prestige (ranked by rating), subscribe (series not yet released, ranked by reservations), new (new releases), hot_search (most searched), must_watch (must-watch picks) or followed (most bookmarked). Each chart is the top 100. |
| `category` | string | No | Optional: keep only real (live-action), comic (animated) or ai (AI-made) dramas on the chart. hot, hot_search and new take all three, must_watch and followed take real and ai, and prestige and subscribe have no categories. A category the chart does not have is rejected. |
| `exact` | string | No | Pass true for exact counts at the same price; false by default. On search it adds review_count and makes like, bookmark and rating counts exact, taking about 5 to 15 seconds longer. On toplist it makes heat, bookmark, like, share and rating counts exact and adds is_finished, about 3 seconds longer. Without it those counts are the platform's rounded figures, marked with *_estimated. |
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "toplist",
  "count": 20,
  "next_page_token": "pt1.A1IqvBjJFLKJMPPUyInOqORg7-0ksEBcSIz74bcspZQgTji8eQ9-0LUuWL61d_Z3WZTpqkOMofTbDiKmebP_aVZSf1SDf8zfYJTQHqqIArQBxC_U2RXvoqGwfiVwlnunkeHtgM6Ppi1b-Yhv51selb0B3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "board": "hot",
      "board_updated_label": "12月27日已更新·基于红果内观看/互动等综合热度排序",
      "bookmark_count": 1059000,
      "bookmark_count_estimated": true,
      "bookmark_count_label": "105.9万收藏",
      "collected_at": "2026-12-27T08:40:05+00:00",
      "cover_url": "https://p3-novel.byteimg.com/novel-pic/9ea2bdaa709f3c9e8e094252965b9ced~tplv-shrink:640:0.image",
      "description": "沧墟方舟抵达二级污染区后，子弹价格先崩盘后因机械怪兽需求暴涨。第五拾荒队队长苏默改造十二腔砂型量产二级弹，与接盘第四拾荒队的赵嫂子达成供货合作。方舟手环系统遭神秘熊猫病毒入侵瘫痪，苏默被误抓入上层区抢修，误入智脑核心舱后系统自行恢复。经此一遭，苏默工坊产能稳步提升，在废土乱世中站稳脚跟。",
      "episode_count": 124,
      "hot_score": 98190000,
      "hot_score_estimated": true,
      "hot_score_label": "9819万热度",
      "id": "7722558818290256921",
      "is_paid": false,
      "like_count": 2100000,
      "like_count_estimated": true,
      "like_count_label": "210万点赞",
      "metric_label": "9819万热度",
      "platform": "hongguo",
      "rank": 1,
      "rating": 9.1,
      "rating_count": 5173,
      "rating_count_label": "5173人评分",
      "rating_scale": 10,
      "share_count": 10000,
      "share_count_estimated": true,
      "share_count_label": "1万分享",
      "status_tags": [
        "新剧"
      ],
      "tags": [
        "漫剧"
      ],
      "title": "废土黑作坊：从造一级弹开始第四季",
      "url": "https://hongguoduanju.com/detail?series_id=7722558818290256921"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | The numerical rank of the series on the specified leaderboard. |
| `results[].id` | The unique platform identifier for the short drama series. |
| `results[].title` | The title of the short drama series. |
| `results[].hot_score` | The platform heat value representing audience engagement. |
| `results[].rating` | The average user score evaluated on a ten-point scale. |
| `results[].bookmark_count` | The total number of users who bookmarked the series. |
| `results[].metric_label` | The platform display string showing the primary sorting metric for the chart. |
| `results[].board_updated_label` | The platform notice detailing when and how the leaderboard was refreshed. |
| `next_page_token` | The pagination token required to access the subsequent page of results. |

### Notes

- Each chart contains up to 100 series delivered across five pages of 20 items each.
- Pass the received next_page_token into page_token to retrieve subsequent pages while keeping all other parameters unchanged.
- Setting exact to true returns non-rounded integer counts rather than estimated values, which increases response time.
- Category filtering applies only to compatible charts: real, comic, and ai for hot, hot_search, and new; real and ai for must_watch and followed.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/toplist.json`](../../../catalog/models/hongguo/toplist.json) · Store page: https://www.sandbase.ai/model/hongguo/toplist
