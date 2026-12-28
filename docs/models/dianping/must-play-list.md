# Dianping City Must-Play List API: pricing, parameters and code examples

`dianping/must-play-list` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-play-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get the complete Dianping Must-Play List for a target city and year, including venue ratings, categories, neighborhoods, average prices, and recommendation reasons.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-play-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-play-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/must-play-list", "city_id": "2"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/must-play-list', {'city_id': '2'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/must-play-list", {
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
	result, err := c.Run(ctx, "dianping/must-play-list", sandbase.Params{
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

Same call via the path form: `POST /v1/api/dianping/must-play-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | integer |  | Optional: the list year, this year by default. must_eat_cities takes 2026, 2025, 2024, 2022 or 2021; must_eat_list takes 2026, 2024, 2022 or 2021; must_play_cities and must_play_list take 2026, 2025 or 2021. Other…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | Dianping city ID, digits, from id on the matching city list (must_eat_cities, must_play_cities or must_stay_cities), such as 1 for Shanghai or 2 for Beijing. A city with no list returns an empty result and is not…  |

## Details

This API retrieves all venues featured on Dianping's annual Must-Play List for a specified city. Provide a numeric city ID and an optional list year to obtain venue details such as ratings, ranks, prices, and category tags. The response returns all entries in a single payload without pagination.

### Use cases

- Identify top-ranked entertainment venues and tourist attractions across major Chinese cities.
- Track venue retention and multi-year streaks on Dianping's annual curated activity lists.
- Enrich travel itinerary builders with neighborhood locations, ratings, and average spending estimates.
- Benchmark commercial activity categories and recreation pricing across regional markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/must-play-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "2"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | Dianping city ID, digits, from id on the matching city list (must_eat_cities, must_play_cities or must_stay_cities), such as 1 for Shanghai or 2 for Beijing. A city with no list returns an empty result and is not charged. |
| `year` | integer | No | Optional: the list year, this year by default. must_eat_cities takes 2026, 2025, 2024, 2022 or 2021; must_eat_list takes 2026, 2024, 2022 or 2021; must_play_cities and must_play_list take 2026, 2025 or 2021. Other years are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "must_play_list",
  "count": 101,
  "platform": "dianping",
  "results": [
    {
      "avg_price": 68,
      "category": "咖啡",
      "category_id": "132",
      "city": "北京",
      "city_id": "2",
      "collected_at": "2026-12-27T08:38:40+00:00",
      "currency": "CNY",
      "has_details": true,
      "image_urls": [
        "https://p0.meituan.com/ugcpic/ed495e88ca2103ed53804e2123be1279%40690w_389h_1e_1c_1l%7Cwatermark%3D0.webp"
      ],
      "landmarks": [],
      "neighborhood": "朝阳公园/团结湖",
      "platform": "dianping",
      "rank": 1,
      "rating": 4.4,
      "rating_scale": 5,
      "recommend_reasons": [
        "日咖夜酒模式, 超大户外草坪宠物友好"
      ],
      "shop_id": "1623349946",
      "shop_name": "ONSITEEE （星火西路店）",
      "shop_url": "https://www.dianping.com/shop/1623349946",
      "star_rating": 4,
      "tags": [],
      "year": 2026,
      "years_on_list": 2,
      "years_on_list_label": "连续2年上榜"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_id` | Unique numeric identifier for the venue on Dianping. |
| `results[].shop_name` | Name of the attraction or entertainment venue. |
| `results[].rank` | Platform display order of the venue within the list. |
| `results[].category` | Primary category or activity type assigned to the venue. |
| `results[].neighborhood` | District or commercial area where the venue is located. |
| `results[].avg_price` | Average spending per person in CNY, which is omitted for most sights and parks. |
| `results[].rating` | Review score on a five-point scale. |
| `results[].recommend_reasons[]` | Curated highlight explaining why the venue is featured. |
| `results[].years_on_list` | Number of years the venue has been included on the list. |
| `results[].has_details` | Boolean flag indicating if full details are populated or if only the shop ID is returned. |

### Notes

- The complete city list returns in a single response without pagination.
- First-time requests for a specific city and year can take between 10 and 40 seconds.
- Accepted values for the year parameter are 2026, 2025, or 2021.
- A city without a list for the specified year returns an empty results array.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/must-play-list.json`](../../../catalog/models/dianping/must-play-list.json) · Store page: https://www.sandbase.ai/model/dianping/must-play-list
