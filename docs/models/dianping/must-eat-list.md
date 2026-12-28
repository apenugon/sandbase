# Dianping City Must-Eat List API: pricing, parameters and code examples

`dianping/must-eat-list` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-eat-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List all restaurants featured on the Dianping Must-Eat List for a specified city and year. Requires a city identifier and accepts an optional historical list year.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-eat-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dianping%2Fmust-eat-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/must-eat-list", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/must-eat-list', {'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dianping/must-eat-list", {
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
	result, err := c.Run(ctx, "dianping/must-eat-list", sandbase.Params{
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

Same call via the path form: `POST /v1/api/dianping/must-eat-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | integer |  | Optional: the list year, this year by default. must_eat_cities takes 2026, 2025, 2024, 2022 or 2021; must_eat_list takes 2026, 2024, 2022 or 2021; must_play_cities and must_play_list take 2026, 2025 or 2021. Other…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | Dianping city ID, digits, from id on the matching city list (must_eat_cities, must_play_cities or must_stay_cities), such as 1 for Shanghai or 2 for Beijing. A city with no list returns an empty result and is not…  |

## Details

This endpoint returns the complete Must-Eat List of dining establishments for a chosen city. Each entry includes restaurant names, ratings, pricing, categories, tags, and years featured on the list. Requests require a numeric city ID and support selecting historical list years.

### Use cases

- Identify top-rated restaurants across various dining categories in a target Chinese city.
- Track multi-year dining trends by comparing which venues remain on the annual list over time.
- Gather average meal costs and neighborhood locations to analyze regional food scenes.
- Feed curated culinary recommendations into local travel guides and itinerary planners.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/must-eat-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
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
  "action": "must_eat_list",
  "count": 157,
  "platform": "dianping",
  "results": [
    {
      "avg_price": 112,
      "category": "农家菜",
      "category_id": "25474",
      "city": "上海",
      "city_id": "1",
      "collected_at": "2026-12-27T08:38:33+00:00",
      "currency": "CNY",
      "has_details": true,
      "image_urls": [
        "https://p0.meituan.net/travelcube/1cf848049d41fa7489d413680db52c4e105616.jpg%40690w_389h_1e_1c_1l%7Cwatermark%3D0"
      ],
      "landmarks": [],
      "neighborhood": "松江镇",
      "platform": "dianping",
      "rank": 1,
      "rating": 4.7,
      "rating_scale": 5,
      "recommend_reasons": [
        "亭台阁楼内品正宗农家味，菜品现烧锅气十足"
      ],
      "shop_id": "18691561",
      "shop_name": "筱爷叔·上海传统手工菜（松江旗舰店）",
      "shop_url": "https://www.dianping.com/shop/18691561",
      "star_rating": 4.5,
      "tags": [
        "5174人推荐\"招牌酱烧勾魂鱼\""
      ],
      "year": 2026,
      "years_on_list": 1,
      "years_on_list_label": "2026年新上榜"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of restaurants returned in the list for the specified city. |
| `results[].shop_id` | Unique identifier for the shop on Dianping. |
| `results[].shop_name` | Full business name of the restaurant. |
| `results[].avg_price` | Average spend per customer in Chinese Yuan (CNY). |
| `results[].rating` | Overall user rating score on a 5-point scale. |
| `results[].category` | Primary cuisine or dining category of the establishment. |
| `results[].neighborhood` | Commercial area or district where the shop is located. |
| `results[].years_on_list` | Total number of years the restaurant has appeared on the list. |
| `results[].has_details` | Indicates whether full restaurant attributes are present in the current response. |

### Notes

- Valid values for the optional year parameter are 2026, 2024, 2022, and 2021; year 2025 is not accepted.
- The endpoint returns the entire city list in a single response without pagination.
- If a shop item returns has_details as false, it contains only the shop_id and fills in on a subsequent call.
- A city without an active list for the selected year returns an empty results array.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/must-eat-list.json`](../../../catalog/models/dianping/must-eat-list.json) · Store page: https://www.sandbase.ai/model/dianping/must-eat-list
