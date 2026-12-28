# Zhuanzhuan Trade-In Price Table API: pricing, parameters and code examples

`zhuanzhuan/recycle-price-table` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-price-table#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List trade-in valuation records for device models within a Zhuanzhuan product category. Filter by category ID or brand ID to inspect model hierarchies, trade-in rankings, and valuation labels.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-price-table#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-price-table#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/recycle-price-table"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/recycle-price-table', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/recycle-price-table", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/recycle-price-table", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/recycle-price-table` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `brand_id` | string |  | A brand ID such as 10530 (Apple): the id on brand rows of categories. Leave it out for every brand; in categories it works only when level is models.  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns device trade-in valuation data across hardware categories or specific brands on Zhuanzhuan. It supplies model IDs, series associations, brand names, and trade-in rank data in a single response. Calls accept an optional category ID, brand ID, and result limit.

### Use cases

- Track trade-in valuation benchmarks across smartphone and laptop catalogs.
- Map device model IDs to brand and series hierarchies for catalog indexing.
- Compare trade-in premium percentages across hardware models.
- Filter recycling table entries for a specific manufacturer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/recycle-price-table" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `brand_id` | string | No | A brand ID such as 10530 (Apple): the id on brand rows of categories. Leave it out for every brand; in categories it works only when level is models. |
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recycle_price_table",
  "count": 4010,
  "platform": "zhuanzhuan",
  "results": [
    {
      "brand_id": "10530",
      "brand_name": "苹果",
      "category_id": "101",
      "collected_at": "2026-12-27T08:48:12+00:00",
      "extra_sell_label": "比回收多卖",
      "extra_sell_pct": 35,
      "letter": "I",
      "model": "iPhone 5",
      "model_id": "2205",
      "platform": "zhuanzhuan",
      "price_label": "最高可卖",
      "rank": 1,
      "series_id": "99"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of model entries returned in the response. |
| `results[].brand_id` | The unique identifier of the brand. |
| `results[].brand_name` | The localized name of the manufacturer or brand. |
| `results[].category_id` | The identifier of the product category. |
| `results[].model` | The commercial name of the hardware model. |
| `results[].model_id` | The unique identifier assigned to the device model. |
| `results[].series_id` | The identifier grouping related models into a product series. |
| `results[].rank` | The positional ranking of the device within the trade-in list. |
| `results[].extra_sell_pct` | The additional percentage margin achieved over standard trade-in recycling. |

### Notes

- The category_id defaults to 101 (phones) when left empty.
- The brand_id parameter restricts the response to a single manufacturer.
- Results return in a single call without pagination controls.
- Setting limit truncates the returned item list to the specified maximum count.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/recycle-price-table.json`](../../../catalog/models/zhuanzhuan/recycle-price-table.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/recycle-price-table
