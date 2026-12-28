# Maoyan Upcoming Movies by City API: pricing, parameters and code examples

`maoyan/coming-soon` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fcoming-soon#inspect)

**Price:** $0.304791 per run in this example (actual price may vary) · **Modes:** sync

List all upcoming movies scheduled for release in a specific city on Maoyan, ordered by release date.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.304791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.304791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcoming-soon#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcoming-soon#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/coming-soon", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/coming-soon', {'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/coming-soon", {
  "city_id": "1"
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
	result, err := c.Run(ctx, "maoyan/coming-soon", sandbase.Params{
		"city_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/coming-soon` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |

## Details

This endpoint returns the full roster of upcoming movie releases listed on Maoyan for a designated city, sorted by release date with undated titles placed at the end. Each item includes details such as movie titles, release dates, cast members, poster links, and audience wish counts. It requires a valid Maoyan city identifier string.

### Use cases

- Track audience interest for unreleased films using wish counts.
- Build a calendar of upcoming cinema releases for local event platforms.
- Monitor presale ticket status across scheduled theatrical titles.
- Display promotional posters and primary cast rosters for arriving titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/coming-soon" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "coming_soon",
  "count": 95,
  "platform": "maoyan",
  "results": [
    {
      "cast": [
        "吴任迪"
      ],
      "city_id": "1",
      "city_name": "北京",
      "collected_at": "2026-12-27T08:41:13+00:00",
      "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e4295814b81ea4fa4609c312aa3a9c3742fbe.jpg?imageMogr2/quality/80",
      "id": "1462924",
      "is_preview_screening": false,
      "platform": "maoyan",
      "rank": 1,
      "release_date": "2026-12-29",
      "release_label": "12月29日 周二",
      "show_summary_label": "2026-12-29 下周二上映",
      "status": "presale",
      "title": "一封没有送出的鸡毛信",
      "total_count": 95,
      "url": "https://m.maoyan.com/asgard/movie/1462924",
      "versions": [],
      "wish_count": 170
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of upcoming movie records returned in the response. |
| `results[].id` | The unique Maoyan identifier for the movie. |
| `results[].title` | The official title of the movie. |
| `results[].rank` | The ordinal position of the movie in Maoyan's upcoming release order. |
| `results[].release_date` | The scheduled theatrical release date in YYYY-MM-DD format, when available. |
| `results[].status` | The current ticketing and release status, such as presale or upcoming. |
| `results[].wish_count` | The total count of users who added the movie to their watchlist. |
| `results[].cast` | The list of lead actors displayed for the movie. |
| `results[].cover_url` | The direct web address for the movie poster image. |

### Notes

- Supply city_id as a digit string, such as "1" for Beijing or "10" for Shanghai.
- The API delivers all scheduled titles in one payload without pagination.
- The optional limit parameter restricts the maximum count of returned movies.
- Ratings are omitted for upcoming titles, and daily screening counts remain empty prior to release.

### Pricing

$0.304791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/coming-soon.json`](../../../catalog/models/maoyan/coming-soon.json) · Store page: https://www.sandbase.ai/model/maoyan/coming-soon
