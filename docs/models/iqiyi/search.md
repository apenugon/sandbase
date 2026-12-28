# iQIYI Video Search Results API: pricing, parameters and code examples

`iqiyi/search` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Fsearch#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search iQIYI for videos matching keyword queries with optional filters for category, upload date, quality, and source site.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/search", "keyword": "纪录片"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/search', {'keyword': '纪录片'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/search", {
  "keyword": "纪录片"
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
	result, err := c.Run(ctx, "iqiyi/search", sandbase.Params{
		"keyword": "纪录片",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | Provides a source-site condition for search. Common values include all, iqiyi, tencent_video, sohu, youku, tudou, acfun, bilibili, ifeng, cntv, and m1905. It narrows search results to those sites and does not mean each…  |
| `sort` | string |  | Controls sorting order for video search results, accepting relevance, newest, or popular. It does not sort by user ratings or episode release sequences, and has no effect when requesting a single video.  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies search terms for the search action, or series, album, and cast-member names for the international album action. The album action does not fetch details directly from album URLs, and available libraries vary…  |
| `quality` | string |  | Filters iQIYI search results by the requested video quality. Common values include all, hd, ultra_hd, 720p, and 1080p. It is not a download or transcoding option, and unlisted values may have no effect.  |
| `category` | string |  | Filters video content by category, accepting allowed values such as movie, tv_series, variety_shows, animation, documentary, advertisement, beauty, car, comedy, entertainment, fashion, finance, game, health, life,…  |
| `published` | string |  | Overrides post date in the search action, accepting all, last_24_hours, last_7_days, or last_30_days. This field is a string filter and does not accept boolean true/false values.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `publish_date` | string |  | Filters search action results by publication timeframe, accepting all, last_24_hours, last_7_days, or last_30_days. This field does not accept YYYY-MM-DD dates, and when both this field and published are present,…  |
| `scrape_additional_info` | string |  | Controls whether iQIYI search results include additional uploader and engagement information. Pass a JSON boolean; the default is true. Setting it to false disables that extra lookup but does not change the EveryInfra…  |

## Details

This API retrieves video search listings from iQIYI matching a specified keyword. Results include video metadata such as duration, category, engagement metrics, and uploader profile details. Calls accept filters for category, video quality, sort order, and publication timeframe.

### Use cases

- Monitor trending video topics and keyword popularity across iQIYI.
- Track uploader profiles and follower metrics within specific content categories.
- Aggregate video engagement statistics like likes, comments, and heat metrics.
- Discover newly uploaded documentary, entertainment, or series content by date.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "纪录片"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search terms for the search action, or series, album, and cast-member names for the international album action. The album action does not fetch details directly from album URLs, and available libraries vary by region. |
| `category` | string | No | Filters video content by category, accepting allowed values such as movie, tv_series, variety_shows, animation, documentary, advertisement, beauty, car, comedy, entertainment, fashion, finance, game, health, life, military, mother_baby, music, news_info, originals, short_films, sports, square_dance, talk_shows, technology, trailers, travel, trending, or all (unrestricted). This parameter filters broad categories rather than cast-member or series tags. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `publish_date` | string | No | Filters search action results by publication timeframe, accepting all, last_24_hours, last_7_days, or last_30_days. This field does not accept YYYY-MM-DD dates, and when both this field and published are present, published takes precedence. |
| `published` | string | No | Overrides post date in the search action, accepting all, last_24_hours, last_7_days, or last_30_days. This field is a string filter and does not accept boolean true/false values. |
| `quality` | string | No | Filters iQIYI search results by the requested video quality. Common values include all, hd, ultra_hd, 720p, and 1080p. It is not a download or transcoding option, and unlisted values may have no effect. |
| `scrape_additional_info` | string | No | Controls whether iQIYI search results include additional uploader and engagement information. Pass a JSON boolean; the default is true. Setting it to false disables that extra lookup but does not change the EveryInfra API price. |
| `site` | string | No | Provides a source-site condition for search. Common values include all, iqiyi, tencent_video, sohu, youku, tudou, acfun, bilibili, ifeng, cntv, and m1905. It narrows search results to those sites and does not mean each site has a detail action. |
| `sort` | string | No | Controls sorting order for video search results, accepting relevance, newest, or popular. It does not sort by user ratings or episode release sequences, and has no effect when requesting a single video. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 14,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "iqiyi",
  "results": [
    {
      "author_avatar_url": "https://img7.iqiyipic.com/passport/20260407/b1/6f/passport_6728634685527680_177556239514929_130_130.jpg",
      "author_follower_count": 787,
      "author_id": "6728634685527680",
      "author_location": "贵州",
      "author_name": "陪娃学英语0.",
      "author_org": "河南飞盛文化传播有限公司",
      "author_video_count": 106,
      "category": "纪录片",
      "category_id": 3,
      "collect_count": 191,
      "comment_count": 0,
      "duration_sec": 785,
      "duration_seconds": 785,
      "heat_count": 250,
      "id": "2529730274334300",
      "image_url": "https://m.iqiyipic.com/u6/image/20260303/b4/20/pv_2529730274334300_d_601_120_160.jpg",
      "like_count": 327,
      "platform": "iqiyi",
      "posted_at": "2026-05-09T19:15:00+00:00",
      "title": "暴涨知识，央妈力荐，适合儿童的科普纪录片。 《小小世界》-岛",
      "url": "https://www.iqiyi.com/v_nnvb62fbcg.html",
      "wide_image_url": "https://m.iqiyipic.com/u6/image/20260303/b4/20/pv_2529730274334300_d_601_480_270.jpg"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the video. |
| `results[].title` | Title of the video item. |
| `results[].url` | Web address pointing directly to the video page on iQIYI. |
| `results[].category` | Content category name assigned to the video. |
| `results[].duration_seconds` | Total duration of the video in seconds. |
| `results[].heat_count` | Platform heat index reflecting current viewer engagement. |
| `results[].like_count` | Number of likes recorded for the video. |
| `results[].author_name` | Username or channel name of the content uploader. |
| `results[].author_follower_count` | Total number of followers associated with the uploader account. |
| `results[].posted_at` | Timestamp indicating when the video was uploaded. |

### Notes

- Results paginate using page_token, where each returned token remains valid for 24 hours.
- Limit values must range between 1 and 50 rows per request, with a default of 20.
- Fields such as posted_at, author information, engagement counts, and wide_image_url may be absent on certain items.
- When both publish_date and published filters are included in a request, published takes precedence.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/search.json`](../../../catalog/models/iqiyi/search.json) · Store page: https://www.sandbase.ai/model/iqiyi/search
