# Meituan City Must-Eat List API: pricing, parameters and code examples

`meituan/must-eat-list` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-eat-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List all restaurants featured on Meituan's annual Must-Eat List for a designated city using its city ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fmust-eat-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fmust-eat-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/must-eat-list", "city_id": "20"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/must-eat-list', {'city_id': '20'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/must-eat-list", {
  "city_id": "20"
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
	result, err := c.Run(ctx, "meituan/must-eat-list", sandbase.Params{
		"city_id": "20",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/meituan/must-eat-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other…  |

## Details

This endpoint returns the complete annual Must-Eat List of restaurants compiled for a specific city. Input a valid Meituan city ID to retrieve all featured shops in a single response without pagination. Detailed metadata is provided for the first ten entries, while subsequent listings return identifiers for lookup via shop detail endpoints.

### Use cases

- Compile annual restaurant award winners across major Chinese dining hubs.
- Track dining trends and popular culinary categories in specific metropolitan areas.
- Extract verified shop identifiers to enrich internal venue directories.
- Analyze average customer spend and neighborhood distributions for top-tier dining spots.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/must-eat-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "20"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "must_eat_list",
  "count": 85,
  "platform": "meituan",
  "results": [
    {
      "avg_price": 32,
      "category": "茶餐厅",
      "city": "广州",
      "city_id": "20",
      "collected_at": "2026-12-27T08:41:49+00:00",
      "currency": "CNY",
      "has_details": true,
      "image_urls": [
        "https://p0.meituan.net/ugcpic/a26679d50b2cdc8307c1b61c8b250d3a%40690w_389h_1e_1c_1l%7Cwatermark%3D0"
      ],
      "landmarks": [
        "南越王博物院"
      ],
      "neighborhood": "西村/西场",
      "platform": "meituan",
      "rank": 1,
      "rating": 4.7,
      "rating_scale": 5,
      "recommend_reasons": [
        "现点现做锅气足，滑蛋叉烧饭蛋滑肉嫩口感丰富"
      ],
      "shop_id": "159486740",
      "shop_name": "公仔堂港式茶餐厅（西村店）",
      "shop_url": "https://www.meituan.com/shop/159486740",
      "star_rating": 4.4,
      "tags": [
        "12人推荐\"柠檬冰橙\""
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
| `count` | Total number of restaurants returned on the list for the city. |
| `results[].shop_id` | Meituan unique identifier for the restaurant venue. |
| `results[].shop_name` | Display name of the restaurant on Meituan. |
| `results[].has_details` | Indicates whether extended metadata fields such as ratings and prices are present in the row. |
| `results[].rank` | Display order of the restaurant on the original page listing. |
| `results[].rating` | Dianping customer review score measured on a 5-point scale. |
| `results[].avg_price` | Average per-person spending amount in Chinese Yuan. |
| `results[].category` | Primary cuisine or dining category assigned to the venue. |
| `results[].years_on_list` | Number of consecutive or cumulative years the venue has appeared on the list. |
| `results[].recommend_reasons[]` | Curated highlights describing why the restaurant is featured. |

### Notes

- Supply city_id as a numeric string, corresponding to valid Meituan city identifiers.
- Only the first 10 items contain full metadata fields; remaining rows return only identifiers and basic location attributes.
- Results return in a single call without pagination; cities with no annual list return an empty results array.
- The optional limit parameter restricts the maximum count of returned records without changing underlying result order.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/must-eat-list.json`](../../../catalog/models/meituan/must-eat-list.json) · Store page: https://www.sandbase.ai/model/meituan/must-eat-list
