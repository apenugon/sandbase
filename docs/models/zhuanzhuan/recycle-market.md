# Zhuanzhuan Trade-In Market Prices API: pricing, parameters and code examples

`zhuanzhuan/recycle-market` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-market#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List trade-in market valuations and demand metrics for device models ordered by popularity. Filter listings by category and brand identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-market#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Frecycle-market#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/recycle-market"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/recycle-market', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/recycle-market", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/recycle-market", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/recycle-market` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `brand_id` | string |  | A brand ID such as 10530 (Apple): the id on brand rows of categories. Leave it out for every brand; in categories it works only when level is models.  |
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns trade-in values, reference rates, recent transaction timestamps, and weekly price trends across models in a selected category. It ranks models by market interest and provides 20 records per page. Callers can filter results by category ID and brand ID, with categories defaulting to phones.

### Use cases

- Track secondary market valuation trends for smartphone models over time.
- Compare trade-in estimates against historical deal values for specific brands.
- Identify the most sought-after device models within a hardware category.
- Monitor day-to-day valuation fluctuations using multi-day price trend logs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/recycle-market" \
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
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recycle_market",
  "count": 20,
  "next_page_token": "pt1.XQYYh5DkumS6BSSho1gdpua-8uaSIUNCfpruntB4GPobblz_phIzYPmHlFXk6egqriNu58LzWt8CJs4d3G2EEU_zg_v6xXoRmoDhfz8xfvp6cie3NzrcP8jZ37I68aVxRxcKL0sZlSKqNMx_xwPotht8q...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "category_id": "101",
      "collected_at": "2026-12-27T08:48:09+00:00",
      "currency": "CNY",
      "data_date": "2026-12-26",
      "heat_change_ratio": -0.002224,
      "heat_index": 7525.2,
      "image_url": "https://pic1.zhuanstatic.com/zhuanzh/379e43d7-3897-4871-9cd9-729d5af33591.jpg",
      "latest_deal_at": "2026-12-27T02:54:09+00:00",
      "latest_deal_buyer": "用***d",
      "latest_price": 6411,
      "model": "iPhone 17 Pro Max",
      "model_id": "1011386",
      "platform": "zhuanzhuan",
      "price_change_ratio": -0.020623,
      "price_trend": [
        {
          "date": "2026-12-19",
          "price": 6546
        }
      ],
      "rank": 1,
      "reference_price": 7357.95
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].model` | Name of the device model. |
| `results[].model_id` | Unique identifier for the device model. |
| `results[].latest_price` | Most recent trade-in price recorded in yuan. |
| `results[].reference_price` | Benchmark trade-in valuation for the model in yuan. |
| `results[].heat_index` | Relative popularity and demand score for the model. |
| `results[].price_change_ratio` | Proportional change in price over the tracking period. |
| `results[].price_trend[].price` | Trade-in price recorded on a specific date in the trend history. |
| `results[].latest_deal_at` | Timestamp of the most recent completed transaction. |

### Notes

- category_id defaults to 101 (phones) when omitted.
- Categories lacking a trade-in market, such as cameras, return an empty results list.
- Each page yields up to 20 models; pass next_page_token into page_token to retrieve the next page.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/recycle-market.json`](../../../catalog/models/zhuanzhuan/recycle-market.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/recycle-market
