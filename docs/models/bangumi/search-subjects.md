# Bangumi Subject Search API: pricing, parameters and code examples

`bangumi/search-subjects` · data API · Bangumi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bangumi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bangumi%2Fsearch-subjects#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Bangumi subjects across anime, books, games, music, and live-action media using text keywords. Returns matched titles, ratings, user counts, tags, and metadata.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bangumi%2Fsearch-subjects#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bangumi%2Fsearch-subjects#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bangumi/search-subjects", "keyword": "三体"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bangumi/search-subjects', {'keyword': '三体'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bangumi/search-subjects", {
  "keyword": "三体"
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
	result, err := c.Run(ctx, "bangumi/search-subjects", sandbase.Params{
		"keyword": "三体",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bangumi/search-subjects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Optional: keep one kind of subject: book, anime, music, game or real (live action).  |
| `keyword` | string | yes | Search words: the title of an anime, book, game, album or live-action work, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

Search Bangumi subjects by title keyword across anime, books, music, games, and live-action entries. Each query returns up to 20 matching records per page including titles, site rankings, ratings, user engagement counts, and media formats. Queries require a text keyword and accept optional filters by subject type and page tokens for pagination.

### Use cases

- Look up user scores and rankings for specific anime or novel titles.
- Retrieve official metadata and cover image links for video games and music albums.
- Track user engagement counts such as how many users completed or wish to view a work.
- Filter Bangumi search results specifically to book, anime, music, game, or live-action categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bangumi/search-subjects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "三体"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words: the title of an anime, book, game, album or live-action work, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |
| `type` | string | No | Optional: keep one kind of subject: book, anime, music, game or real (live action). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_subjects",
  "count": 20,
  "next_page_token": "pt1.mhdXaMsQqB5zPthPVhHYRhajJUg-bYcBueUJaVsiaq73yM-fT_BOsYX5bnoKD9iGqWjHuGSwMY-sVXhrvbmlkfRCxykW0V7XIapmLasTrJ-LF7YQHoXfVN0w8MyKMB3p00-yZ8yc7HVZihFCenpfc2ddw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bangumi",
  "results": [
    {
      "collected_at": "2026-12-27T08:37:38+00:00",
      "cover_url": "https://lain.bgm.tv/pic/cover/l/da/52/9585_ZhcrW.jpg",
      "date": "2008-01-01",
      "doing_count": 61,
      "done_count": 2473,
      "episode_count": 36,
      "id": "9585",
      "intro": "文化大革命如火如荼进行的同时。军方探寻外星文明的绝秘计划“红岸工程”取得了突破性进展。但在按下发射键的那一刻，历经劫难的叶文洁没有意识到，她彻底改变了人类的命运。地球文明向宇宙发出的第一声啼鸣，以太阳为中心，以光速向宇宙深处飞驰……\r\n　　四光年外，“三体文明”正苦苦挣扎——三颗无规则运行的太阳主导下的百余次毁灭...",
      "is_nsfw": false,
      "original_title": "三体",
      "platform": "bangumi",
      "platform_label": "小说",
      "rank": 1,
      "rating": 8.4,
      "rating_count": 1729,
      "rating_scale": 10,
      "site_rank": 148,
      "tags": [
        "刘慈欣"
      ],
      "title": "三体",
      "total_count": 3247,
      "type": "book",
      "url": "https://bgm.tv/subject/9585",
      "wish_count": 138
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique subject identifier string on Bangumi. |
| `results[].type` | Media category of the subject, such as book, anime, music, game, or real. |
| `results[].title` | Chinese or primary title of the subject. |
| `results[].original_title` | Original native title of the work. |
| `results[].rating` | Average user rating scored on a 10-point scale. |
| `results[].site_rank` | Overall ranking position of the subject on Bangumi, present only for ranked entries. |
| `results[].tags` | List of user-assigned topic and category tags. |
| `results[].done_count` | Number of users who marked the subject as completed. |
| `next_page_token` | Token to supply as page_token in the next request to fetch the subsequent page of results. |

### Notes

- The keyword parameter accepts up to 100 characters.
- Filter subjects to a single category by passing 'book', 'anime', 'music', 'game', or 'real' in the type parameter.
- Pagination returns 20 items per page; pass next_page_token into page_token with unchanged query parameters to fetch the next page.
- The site_rank field is present only for subjects that have attained an official platform ranking.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bangumi/search-subjects.json`](../../../catalog/models/bangumi/search-subjects.json) · Store page: https://www.sandbase.ai/model/bangumi/search-subjects
