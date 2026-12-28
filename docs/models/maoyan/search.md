# Maoyan Movie Search API: pricing, parameters and code examples

`maoyan/search` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fsearch#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Maoyan for movies, series, and shows matching a title keyword. Returns titles, ratings, cast, directors, release dates, and location-specific screening statuses.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/search", "keyword": "沙丘"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/search', {'keyword': '沙丘'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/search", {
  "keyword": "沙丘"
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
	result, err := c.Run(ctx, "maoyan/search", sandbase.Params{
		"keyword": "沙丘",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city_id` | string |  | Optional: the city whose showings status refers to (the id on cities rows); Beijing when left out. The films found do not depend on the city.  |
| `keyword` | string | yes | Film title words in Chinese or English, up to 50 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

Search Maoyan's catalog using title keywords in Chinese or English. Each query returns matching media entries with ratings, release schedules, genres, and regional screening statuses. An optional city parameter evaluates screening status for specific regions, while results paginate in sets of 20.

### Use cases

- Retrieve Maoyan identifiers and metadata for titles in a media library.
- Track current and upcoming theatrical screening statuses for specific cities.
- Compare audience ratings and wish counts across movie franchises or sequels.
- Display localized release dates and available projection formats for upcoming films.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "沙丘"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Film title words in Chinese or English, up to 50 characters. |
| `city_id` | string | No | Optional: the city whose showings status refers to (the id on cities rows); Beijing when left out. The films found do not depend on the city. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold 20 films. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1._9mWuHHxJCnLCorWeVqm3WLnJ56vO_OmpvKix6MHf60hUsqgSK0wv7vUoMJKRdwsbhJrNU01FhE5K4l4tB-EjicGaGtqzM1amrD_vUTxyGLCxtAzohV2LMtqkKBr2_RNZNVTM-KJuVmhGqELGEQ5ZauR5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "maoyan",
  "results": [
    {
      "aliases": [
        "沙丘3"
      ],
      "cast": [
        "提莫西·查拉梅"
      ],
      "collected_at": "2026-12-27T08:41:18+00:00",
      "countries": [
        "美国"
      ],
      "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429586e8016e3bf88c73580e9f2c0e75e4a1.jpg?imageMogr2/quality/80",
      "directors": [
        "丹尼斯·维伦纽瓦"
      ],
      "duration_sec": 9060,
      "duration_seconds": 9060,
      "english_title": "DUNE:PART THREE",
      "genres": [
        "科幻"
      ],
      "id": "1503101",
      "platform": "maoyan",
      "rank": 1,
      "release_date": "2026-12-31",
      "release_label": "2026-12-31 12:00中国大陆上映",
      "status": "presale",
      "title": "沙丘3",
      "total_count": 51,
      "type_label": "电影",
      "url": "https://m.maoyan.com/asgard/movie/1503101",
      "versions_label": "IMAX 2D/CINITY 2D",
      "wish_count": 188698
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the movie on Maoyan. |
| `results[].title` | Main title of the film in Chinese. |
| `results[].english_title` | English title of the film. |
| `results[].rating` | Audience rating score on a 10-point scale. |
| `results[].status` | Current screening status such as presale, released, or showing for the evaluated city. |
| `results[].cast` | List of primary actors appearing in the production. |
| `results[].directors` | List of directors credited for the production. |
| `results[].total_count` | Total count of titles matching the search keyword. |
| `next_page_token` | Token used to fetch the subsequent page of search results. |

### Notes

- Keywords accept Chinese or English text up to 50 characters, returning exact and fuzzy title matches.
- Pagination yields 20 results per page; provide the previous response's next_page_token value into page_token to retrieve subsequent records.
- The city_id parameter determines the context for the status field and defaults to Beijing when omitted.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/search.json`](../../../catalog/models/maoyan/search.json) · Store page: https://www.sandbase.ai/model/maoyan/search
