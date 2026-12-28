# Meituan Food Shop Counts by Area API: pricing, parameters and code examples

`meituan/food-filters` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Ffood-filters#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Look up restaurant and food venue counts for a Meituan city broken down by district, business area, metro line, and station.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Ffood-filters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Ffood-filters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/food-filters", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/food-filters', {'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/food-filters", {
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
	result, err := c.Run(ctx, "meituan/food-filters", sandbase.Params{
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

Same call via the path form: `POST /v1/api/meituan/food-filters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city_id` | string | yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other…  |

## Details

This endpoint returns food shop counts across a designated Meituan city, detailing totals for administrative districts, commercial zones, and subway stops. It requires a numeric Meituan city identifier. Cities without subway networks return an empty metro list, and invalid city identifiers return empty results.

### Use cases

- Compare restaurant density across administrative districts within a target city.
- Evaluate food business volume near transit hubs by analyzing station-level totals.
- Identify high-density dining areas by reviewing commercial zone shop numbers.
- Measure total culinary store capacity across different metropolitan regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/food-filters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "food_filters",
  "platform": "meituan",
  "results": {
    "category_id": "1",
    "city_id": "1",
    "collected_at": "2026-12-27T08:41:47+00:00",
    "districts": [
      {
        "business_areas": [
          {
            "id": "1162",
            "name": "大望路",
            "shop_count": 1572
          }
        ],
        "id": "14",
        "name": "朝阳区",
        "shop_count": 50611
      }
    ],
    "metro_lines": [
      {
        "id": "342",
        "name": "1号线八通线",
        "shop_count": 27101,
        "stations": [
          {
            "id": "8594",
            "latitude": 39.849012,
            "longitude": 116.679127,
            "name": "环球度假区",
            "shop_count": 55
          }
        ]
      }
    ],
    "platform": "meituan",
    "shop_count": 379554
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.city_id` | The numeric Meituan city identifier matching the request. |
| `results.shop_count` | The total number of food shops across the entire city. |
| `results.districts[].name` | The name of the administrative district. |
| `results.districts[].shop_count` | The total number of food shops located within the district. |
| `results.districts[].business_areas[].name` | The name of the commercial zone within the district. |
| `results.districts[].business_areas[].shop_count` | The total number of food shops situated in the commercial zone. |
| `results.metro_lines[].name` | The name or number of the metro line. |
| `results.metro_lines[].stations[].name` | The name of the metro station. |
| `results.metro_lines[].stations[].shop_count` | The total number of food shops located near the metro station. |

### Notes

- The city_id parameter must be a digit string representing a Meituan city identifier, such as 1 for Beijing or 10 for Shanghai.
- Cities lacking an operational subway system return an empty metro_lines array.
- Submitting an unknown city ID or one without listed food shops yields an empty result object.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/food-filters.json`](../../../catalog/models/meituan/food-filters.json) · Store page: https://www.sandbase.ai/model/meituan/food-filters
