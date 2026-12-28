# Dianping City Must-Stay Hotels API: pricing, parameters and code examples

`dianping/must-stay-list` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-stay-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve the complete Must-Stay List of hotels for a specified city on Dianping using its city ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-stay-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-stay-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/must-stay-list", "city_id": "2"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/must-stay-list', {'city_id': '2'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/must-stay-list", {
  "city_id": "2"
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
	result, err := c.Run(ctx, "dianping/must-stay-list", sandbase.Params{
		"city_id": "2",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dianping/must-stay-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | Dianping city ID, digits, from id on the matching city list (must_eat_cities, must_play_cities or must_stay_cities), such as 1 for Shanghai or 2 for Beijing. A city with no list returns an empty result and is not…  |

## Details

This endpoint returns the curated Must-Stay hotel list for a given city ID on Dianping. Each record contains hotel details including name, star rating, review score, category, neighborhood, and appearance history on the list. All entries return in a single response without pagination.

### Use cases

- Analyze premier hotel distributions and categories across different Chinese cities.
- Track which accommodations maintain multi-year tenure on curated travel lists.
- Populate city travel guides with top-rated lodging options.
- Benchmark hotel popularity indicators and guest attendance figures within specific neighborhoods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/must-stay-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "2"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | Dianping city ID, digits, from id on the matching city list (must_eat_cities, must_play_cities or must_stay_cities), such as 1 for Shanghai or 2 for Beijing. A city with no list returns an empty result and is not charged. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "must_stay_list",
  "count": 47,
  "platform": "dianping",
  "results": [
    {
      "category": "五星级酒店",
      "city": "北京",
      "city_id": "2",
      "collected_at": "2026-12-27T08:38:47+00:00",
      "has_details": true,
      "image_urls": [
        "https://p0.meituan.net/tdchoteldark/31ba9f22fde82ad38fd10b5038b8766b163065.jpg%401035w_495h_1e_1c_1l_80q%7Cwatermark%3D0"
      ],
      "landmarks": [],
      "neighborhood": "紫竹桥",
      "platform": "dianping",
      "rank": 1,
      "rating": 4.9,
      "rating_scale": 5,
      "recommend_reasons": [],
      "shop_id": "l9E0cOuEouCvEOrd",
      "shop_name": "北京香格里拉饭店",
      "shop_url": "https://www.dianping.com/shop/l9E0cOuEouCvEOrd",
      "star_rating": 5,
      "tags": [
        "46.1万人去过"
      ],
      "year": 2021,
      "years_on_list": 3,
      "years_on_list_label": "连续3年上榜"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific platform action executed for this query. |
| `count` | The total number of hotel entries returned in the results array. |
| `results[].shop_id` | The unique Dianping identifier for the hotel shop. |
| `results[].shop_name` | The name of the hotel. |
| `results[].category` | The hotel star classification or tier label. |
| `results[].rating` | The user review rating scored out of the value in rating_scale. |
| `results[].neighborhood` | The local district or commercial zone where the hotel is located. |
| `results[].rank` | The sequential display order of the hotel within the list. |
| `results[].years_on_list` | The number of consecutive or total years the hotel has appeared on the list. |
| `results[].tags[]` | Platform metrics and visitor counters, such as historical visitor volume. |

### Notes

- Pass a numeric city_id string from must_stay_cities; invalid cities or cities lacking a list return an empty results array.
- The full list returns in a single response without pagination, though first-time queries for a city can take between 10 and 40 seconds.
- Use the optional limit parameter to cap the number of returned records.
- If a hotel entry has has_details set to false, it returns only shop_id on that query and populates on subsequent attempts.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/must-stay-list.json`](../../../catalog/models/dianping/must-stay-list.json) · Store page: https://www.sandbase.ai/model/dianping/must-stay-list
