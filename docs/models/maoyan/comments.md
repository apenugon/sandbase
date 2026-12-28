# Maoyan Film Short Reviews API: pricing, parameters and code examples

`maoyan/comments` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fcomments#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List short reviews and ratings for a film on Maoyan using a movie identifier or film URL. Filter by latest entries or top reviews.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/comments", "movie_id": "1552906"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/comments', {'movie_id': '1552906'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/comments", {
  "movie_id": "1552906"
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
	result, err := c.Run(ctx, "maoyan/comments", sandbase.Params{
		"movie_id": "1552906",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | latest (default) puts the newest first, 15 per page, up to about the newest 1,000; hot returns Maoyan's 10 top reviews on one page.  |
| `movie_id` | string | yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint retrieves short user reviews for a specific film on Maoyan. Provide a numeric movie identifier or a Maoyan film URL, with options to order by newest or top reviews. Responses include reviewer profile details, rating scores, review text, and engagement counts.

### Use cases

- Analyze audience sentiment and reception for newly released theatrical films.
- Monitor user ratings and viewer commentary across different geographic regions.
- Track engagement metrics such as likes and replies on top community reviews.
- Display audience review snippets on movie detail and discovery dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"movie_id": "1552906"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `movie_id` | string | Yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or https://www.maoyan.com/films/1552906. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. With sort set to latest pages hold 15 reviews; hot has a single page. |
| `sort` | string | No | latest (default) puts the newest first, 15 per page, up to about the newest 1,000; hot returns Maoyan's 10 top reviews on one page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 15,
  "next_page_token": "pt1.vrLLTzE7oBykpF5SJEAq9o6lSvNZIs9VcHNamUkh5TUHRLJHHp-4z_2VsEjRPQqagvD9s9NT44i_Y2rhfZm8Tb4W2I9sKHFgtAbwPEFa9CnB6zd4k2pjWMjaQ5piHj8_3FbBLPtAW1RAcsS-HmPE8x2Zu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "maoyan",
  "results": [
    {
      "author_avatar_url": "https://img.meituan.net/maoyanuser/675d3a8bbe27febcf1ccd8c2a25d891210399.png",
      "author_id": "1438365940",
      "author_level": 2,
      "author_location": "青岛",
      "author_name": "iaF682152647",
      "collected_at": "2026-12-27T08:41:27+00:00",
      "id": "1231807783",
      "is_spoiler": false,
      "like_count": 0,
      "movie_id": "1552906",
      "platform": "maoyan",
      "posted_at": "2026-12-27T08:38:42+00:00",
      "rank": 1,
      "rating": 10,
      "rating_scale": 10,
      "reply_count": 0,
      "tags": [
        "购票好评"
      ],
      "text": "画质不错，挺好看",
      "total_count": 29514
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of reviews returned in the current page. |
| `next_page_token` | Token to pass in the next request to fetch the subsequent page of reviews. |
| `pagination.has_more` | Indicates whether additional review pages exist. |
| `results[].id` | Unique identifier for the review entry. |
| `results[].author_name` | Screen name of the reviewer. |
| `results[].author_location` | Reported city or location of the reviewer. |
| `results[].rating` | User rating assigned to the film, scored out of 10. |
| `results[].text` | Text content of the short review. |
| `results[].total_count` | Total count of short reviews recorded for the film on Maoyan. |

### Notes

- Accepts numeric movie IDs or full Maoyan film links (such as https://m.maoyan.com/movie/1552906 or https://www.maoyan.com/films/1552906).
- Sorting by latest yields 15 reviews per page up to roughly 1,000 entries, while sorting by hot yields 10 reviews on a single page.
- Pass next_page_token into page_token to retrieve subsequent pages until next_page_token is absent or has_more is false.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/comments.json`](../../../catalog/models/maoyan/comments.json) · Store page: https://www.sandbase.ai/model/maoyan/comments
