# Meituan City Must-Play List API: pricing, parameters and code examples

`meituan/must-play-list` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-play-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List all attractions, entertainment venues, and sights featured on the annual Must-Play list for a specified city.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fmust-play-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fmust-play-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/must-play-list", "city_id": "20"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/must-play-list', {'city_id': '20'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/must-play-list", {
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
	result, err := c.Run(ctx, "meituan/must-play-list", sandbase.Params{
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

Same call via the path form: `POST /v1/api/meituan/must-play-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other…  |

## Details

This endpoint returns the complete annual Must-Play list for a destination in a single response without pagination. It requires a Meituan city identifier and supports an optional limit parameter to cap the number of returned venues. The top entries include extended venue details such as Dianping ratings and categories, while subsequent entries provide identifiers for follow-up lookups.

### Use cases

- Extract top-recommended tourist destinations and venues for travel itinerary generators.
- Collect Meituan shop identifiers to feed detailed location and photo lookup tools.
- Analyze recurring venue selections across consecutive annual city lists.
- Power local entertainment and sightseeing recommendation feeds for city travelers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/must-play-list" \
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
  "action": "must_play_list",
  "count": 56,
  "platform": "meituan",
  "results": [
    {
      "avg_price": 62,
      "category": "集市",
      "city": "广州",
      "city_id": "20",
      "collected_at": "2026-12-27T08:41:52+00:00",
      "currency": "CNY",
      "has_details": true,
      "image_urls": [
        "https://p0.meituan.com/ugcpic/f38224b3104bbbfd3343ee4354f9b61a%40690w_389h_1e_1c_1l%7Cwatermark%3D0.webp"
      ],
      "landmarks": [],
      "neighborhood": "芳村",
      "platform": "meituan",
      "rank": 1,
      "rating": 4.9,
      "rating_scale": 5,
      "recommend_reasons": [
        "华南最大花卉地标, 鲜切花白菜价购全球品种"
      ],
      "shop_id": "115309469",
      "shop_name": "岭南花卉市场",
      "shop_url": "https://www.meituan.com/shop/115309469",
      "star_rating": 5,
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
| `count` | Total number of venues returned in the list. |
| `results[].shop_id` | Meituan venue identifier used to query item details and photos. |
| `results[].shop_name` | Name of the venue, present when details are populated. |
| `results[].has_details` | Boolean indicating whether detailed attributes are included in the item. |
| `results[].rank` | Display order of the venue on the list. |
| `results[].rating` | Dianping user review score on a five-point scale. |
| `results[].avg_price` | Average expense per person in Chinese Yuan, which may be absent for sights. |
| `results[].recommend_reasons[]` | Featured editorial highlights explaining why the venue was selected. |
| `results[].years_on_list` | Number of years the venue has been included on the list. |

### Notes

- The city_id parameter requires a valid Meituan city digit string, such as 20 for Guangzhou.
- The complete list is returned at once without pagination, returning an empty list if a city has no list for the current year.
- Only the first five items contain full detail fields like names and ratings; use the shop_id with detail endpoints for subsequent entries.
- Setting limit caps the maximum number of items returned in the array.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/must-play-list.json`](../../../catalog/models/meituan/must-play-list.json) · Store page: https://www.sandbase.ai/model/meituan/must-play-list
