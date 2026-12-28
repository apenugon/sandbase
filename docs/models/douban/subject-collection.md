# Douban Official Charts and Rankings API: pricing, parameters and code examples

`douban/subject-collection` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fsubject-collection#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Retrieve ranked entries from official Douban charts and collections using a collection identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fsubject-collection#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fsubject-collection#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/subject-collection", "collection_id": "movie_top250"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/subject-collection', {'collection_id': 'movie_top250'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/subject-collection", {
  "collection_id": "movie_top250"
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
	result, err := c.Run(ctx, "douban/subject-collection", sandbase.Params{
		"collection_id": "movie_top250",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/subject-collection` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 entries per page. Each page is one call; the last page…  |
| `collection_id` | string | yes | An official Douban chart or list, such as movie_top250 (Top 250 films), movie_showing (in cinemas now), movie_hot_gaia (popular films), tv_hot (popular TV), book_bestseller (bestselling books), book_nonfiction (new…  |

## Details

This endpoint returns ranked media entries from official Douban lists such as top movies, current theatrical releases, hot TV shows, and bestselling books. It requires a valid collection identifier and accepts an optional page token for subsequent pages.

### Use cases

- Displaying the top 250 highest-rated films inside an entertainment catalog.
- Tracking popular movies currently screening in theaters.
- Monitoring weekly bestselling books and popular music singles.
- Auditing rating counts and scores across trending television series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/subject-collection" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"collection_id": "movie_top250"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `collection_id` | string | Yes | An official Douban chart or list, such as movie_top250 (Top 250 films), movie_showing (in cinemas now), movie_hot_gaia (popular films), tv_hot (popular TV), book_bestseller (bestselling books), book_nonfiction (new nonfiction) or music_single (popular music). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 entries per page. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "subject_collection",
  "count": 20,
  "next_page_token": "pt1.uizjkJt3QjttEPtpO-uWBYz8qH1-8Yy9yrBXGePwHztz6ppl78F1xy1OwKMW4Tc6KlCvLCh7ryTebVnGZWG-YoQl6Y3z0F9TO35gMmmp1s94TlPxsyqQISGUzrQdEoqFlwKjHhPzIlo2M6dCNDuwJWjVG...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "douban",
  "results": [
    {
      "collected_at": "2026-12-27T18:13:56+00:00",
      "collection_title": "豆瓣电影 Top250",
      "cover_url": "https://img3.doubanio.com/view/photo/m_ratio_poster/public/p2936346968.jpg",
      "excerpt": "希望让人自由。",
      "has_online_watch": true,
      "id": "1292052",
      "info_label": "1994 / 美国 / 剧情 犯罪 / 弗兰克·德拉邦特 / 蒂姆·罗宾斯 摩根·弗里曼",
      "platform": "douban",
      "rank": 1,
      "rating": 9.7,
      "rating_count": 3376315,
      "rating_scale": 10,
      "subject_type": "movie",
      "title": "肖申克的救赎",
      "url": "https://movie.douban.com/subject/1292052/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the Douban subject item. |
| `results[].title` | Title of the media subject. |
| `results[].rank` | Numerical position of the item within the ranking list. |
| `results[].rating` | Average user rating score out of the maximum rating scale. |
| `results[].rating_count` | Total count of user ratings submitted for the item. |
| `results[].info_label` | Metadata summary showing release year, region, genre, directors, and cast. |
| `results[].cover_url` | Direct URL to the poster or cover image. |
| `next_page_token` | Pagination token required to fetch the next set of results. |

### Notes

- Valid `collection_id` values include options such as movie_top250, movie_showing, tv_hot, and book_bestseller.
- Results contain up to 20 entries per page in chart order.
- Omit `page_token` on the first call, then pass `next_page_token` to advance through subsequent pages.
- The final page omits `next_page_token` and marks `pagination.has_more` as false.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/subject-collection.json`](../../../catalog/models/douban/subject-collection.json) · Store page: https://www.sandbase.ai/model/douban/subject-collection
