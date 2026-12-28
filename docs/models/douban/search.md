# Douban Media Search API: pricing, parameters and code examples

`douban/search` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fsearch#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for Douban media items including movies, books, and music by keyword and category filters.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/search", "keyword": "星际穿越"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/search', {'keyword': '星际穿越'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/search", {
  "keyword": "星际穿越"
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
	result, err := c.Run(ctx, "douban/search", sandbase.Params{
		"keyword": "星际穿越",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Overrides search_type to filter item discovery by category (all, movie, book, or music). Filters catalog entry types only and does not select between reviews (long reviews) and comments (short comments), which are…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies the title or topic search query to discover Douban media items across movies, books, and music. Does not perform full-text searching inside long reviews or group topics.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `search_type` | string |  | Filters item category discovery using all (default), movie, book, or music. When type is provided simultaneously, type takes precedence; unrecognized values fall back to all.  |

## Details

This endpoint queries Douban's catalog to discover media entries matching a search term. It accepts a text keyword alongside optional category filters for movies, books, or music, returning metadata such as titles, ratings, and IDs. Pagination tokens permit retrieval of sequential pages of matching results.

### Use cases

- Find Douban subject IDs and URLs for movies matching a specific title.
- Look up average audience ratings and total vote counts across media categories.
- Extract basic credit information including directors and cast lists for films.
- Verify online viewing availability and release years for catalogued works.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "星际穿越"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the title or topic search query to discover Douban media items across movies, books, and music. Does not perform full-text searching inside long reviews or group topics. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `search_type` | string | No | Filters item category discovery using all (default), movie, book, or music. When type is provided simultaneously, type takes precedence; unrecognized values fall back to all. |
| `type` | string | No | Overrides search_type to filter item discovery by category (all, movie, book, or music). Filters catalog entry types only and does not select between reviews (long reviews) and comments (short comments), which are governed by action type. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 2,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "douban",
  "results": [
    {
      "cast": [
        "马修·麦康纳"
      ],
      "cover_url": "https://qnmob3-sign.doubanio.com/view/photo/large/public/p2614988097.jpg?sa_cv=14acc3d6a8fd6068ac55d513bd7ed648&sa_ct=6b315560&imageView2/0/q/80/w/9999/h/120...",
      "director": "克里斯托弗·诺兰",
      "has_online_watch": true,
      "id": "1889243",
      "info_label": "美国 英国 加拿大 / 剧情 科幻 冒险 / 克里斯托弗·诺兰 / 马修·麦康纳 安妮·海瑟薇",
      "platform": "douban",
      "rating": 9.4,
      "rating_count": 2251007,
      "rating_scale": 10,
      "subject_type": "movie",
      "title": "星际穿越",
      "url": "https://movie.douban.com/subject/1889243/",
      "year": 2014
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of items returned in the current response. |
| `next_page_token` | Token passed into subsequent queries to fetch the next page of results, or null if on the last page. |
| `results[].id` | Unique identifier for the Douban subject item. |
| `results[].title` | Title of the media item. |
| `results[].subject_type` | Media category of the item, such as movie, book, or music. |
| `results[].rating` | Average user rating score for the subject out of the maximum rating scale. |
| `results[].rating_count` | Total count of user ratings submitted for the subject. |
| `results[].cast[]` | Name of an actor or performer associated with the title. |
| `results[].year` | Release or publication year of the media work. |
| `results[].has_online_watch` | Boolean indicating whether online viewing streaming options are available on Douban. |

### Notes

- Pass next_page_token from the previous response into page_token to retrieve subsequent results within 24 hours.
- The limit parameter controls the item count per request from 1 to 50, defaulting to 20.
- Filtering by type or search_type accepts all, movie, book, or music, with type taking priority when both are supplied.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/search.json`](../../../catalog/models/douban/search.json) · Store page: https://www.sandbase.ai/model/douban/search
