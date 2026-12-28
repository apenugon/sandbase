# Zhuanzhuan Model Resale Prices API: pricing, parameters and code examples

`zhuanzhuan/market-price` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fmarket-price#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up second-hand market valuations, active listing ranges, and weekly pricing trends for a specific product model ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fmarket-price#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fmarket-price#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/market-price", "model_id": "129387"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/market-price', {'model_id': '129387'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/market-price", {
  "model_id": "129387"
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
	result, err := c.Run(ctx, "zhuanzhuan/market-price", sandbase.Params{
		"model_id": "129387",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/market-price` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `model_id` | string | yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too.  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns historical deal statistics and active listing price ranges for a designated model ID in Chinese Yuan. It provides minimum, maximum, and average pricing across weekly intervals spanning approximately six months. Requests require a model identifier and accept an optional category identifier.

### Use cases

- Track historical resale depreciation for specific smartphone models over six-month periods.
- Compare completed transaction price ranges against active seller listing ranges for valuation analysis.
- Monitor weekly average pricing fluctuations to identify secondary market supply shifts.
- Evaluate baseline market values for used consumer electronics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/market-price" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model_id": "129387"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `model_id` | string | Yes | A model ID such as 129387 (iPhone 15), from the model_id on recycle_models, search or item_detail rows. The id on model rows of categories works too. |
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "market_price",
  "platform": "zhuanzhuan",
  "results": {
    "category_id": "101",
    "collected_at": "2026-12-27T08:47:50+00:00",
    "currency": "CNY",
    "deal_note": "成交价数据始终来源于转转平台真实成交金额。",
    "deal_price_max": 6600,
    "deal_price_min": 1200,
    "deal_trend": [
      {
        "avg_price": 3054,
        "end_date": "2026-07-05",
        "has_data": true,
        "price_max": 5288,
        "price_min": 2168,
        "start_date": "2026-06-29",
        "week_label": "6.29-7.5"
      }
    ],
    "model": "iPhone 15",
    "model_id": "129387",
    "platform": "zhuanzhuan",
    "sale_note": "二手商品「一物一价」，价格均由卖家自助设定，您看到的是统计周期内在售商品的价格。",
    "sale_price_max": 6700,
    "sale_price_min": 1200,
    "sale_trend": [
      {
        "avg_price": 3126,
        "end_date": "2026-07-05",
        "has_data": true,
        "price_max": 5358,
        "price_min": 2168,
        "start_date": "2026-06-29",
        "week_label": "6.29-7.5"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.model` | Model name corresponding to the queried identifier. |
| `results.currency` | Currency code for all reported monetary values, typically CNY. |
| `results.deal_price_min` | Lowest completed transaction amount recorded for the model. |
| `results.deal_price_max` | Highest completed transaction amount recorded for the model. |
| `results.sale_price_min` | Lowest active listing asking amount recorded for the model. |
| `results.sale_price_max` | Highest active listing asking amount recorded for the model. |
| `results.deal_trend[].avg_price` | Average completed deal price during the specified weekly window. |
| `results.deal_trend[].week_label` | Calendar range label for the weekly tracking interval. |
| `results.sale_trend[].price_max` | Peak asking price among active listings during the specified weekly interval. |

### Notes

- Queries require a valid model_id obtained from search, item details, or category model lists.
- The category_id parameter defaults to 101 (phones) when omitted from the request.
- Models with no secondary market activity return an empty result.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/market-price.json`](../../../catalog/models/zhuanzhuan/market-price.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/market-price
