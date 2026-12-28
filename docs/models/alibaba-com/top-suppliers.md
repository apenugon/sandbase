# Alibaba.com Category Supplier Rankings API: pricing, parameters and code examples

`alibaba-com/top-suppliers` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Ftop-suppliers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List ranked Alibaba.com suppliers within a specific leaf category based on recent sales performance or buyer counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Ftop-suppliers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Ftop-suppliers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/top-suppliers", "category_id": "201218604"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/top-suppliers', {'category_id': '201218604'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/top-suppliers", {
  "category_id": "201218604"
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
	result, err := c.Run(ctx, "alibaba-com/top-suppliers", sandbase.Params{
		"category_id": "201218604",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/top-suppliers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `rank_type` | string |  | Which ranking on top_suppliers: best_sellers (sales in the last 90 days, default) or most_popular (buyers in the last 90 days).  |
| `category_id` | string | yes | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |

## Details

Retrieve supplier leaderboards for a designated leaf category on Alibaba.com. Each record includes supplier verification status, ratings, on-time delivery rates, and recent transaction metrics such as 90-day sales volume. Requests require a leaf category identifier and accept options to rank by sales volume or buyer activity.

### Use cases

- Benchmark supplier transaction volumes and response speeds in a target product category.
- Screen high-volume manufacturers based on on-time delivery performance and verified status.
- Track category market leaders across 90-day sales figures and buyer retention metrics.
- Identify top suppliers with large factory footprints and established operating histories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/top-suppliers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "201218604"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
| `rank_type` | string | No | Which ranking on top_suppliers: best_sellers (sales in the last 90 days, default) or most_popular (buyers in the last 90 days). |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_suppliers",
  "count": 11,
  "platform": "alibaba_intl",
  "results": [
    {
      "ability_tags": [
        "Cross-category consolidation"
      ],
      "collected_at": "2026-12-27T09:02:17+00:00",
      "company_id": "50079470",
      "employee_count": 150,
      "employee_count_estimated": true,
      "employee_count_label": "150+ staff",
      "factory_area_m2": 11000,
      "factory_area_m2_estimated": true,
      "factory_area_m2_label": "11,000+ ㎡",
      "image_urls": [
        "https://sc02.alicdn.com/kf/H28ee87f426554b67b80a24e9212a7035f.jpg"
      ],
      "interested_buyer_90d_count": 375,
      "interested_buyer_90d_count_label": "350+",
      "is_gold_supplier": true,
      "is_trade_assured": true,
      "is_verified": true,
      "is_verified_pro": false,
      "join_years": 17,
      "logo_url": "https://sc04.alicdn.com/kf/HTB1G109tLiSBuNkSnhJq6zDcpXa5.jpg",
      "on_time_delivery_rate": 94.1,
      "platform": "alibaba_intl",
      "products": [],
      "rank": 1,
      "rating": 4.1,
      "rating_scale": 5,
      "repeat_buyer_90d_count": 7,
      "repeat_buyer_90d_count_label": "<10",
      "repurchase_rate": 9,
      "response_time_label": "≤2h",
      "review_count": 100,
      "review_count_estimated": true,
      "review_count_label": "100+",
      "sales_amount_180d_label": "$480K+",
      "sales_amount_90d": 278648.62,
      "sales_amount_90d_label": "$278.6K+",
      "shop_id": "szjunuo",
      "shop_name": "Shenzhen Junuo Electronics Co., Ltd.",
      "url": "https://szjunuo.en.alibaba.com/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Position of the supplier in the category ranking starting from 1. |
| `results[].shop_name` | Registered business name of the supplier storefront. |
| `results[].sales_amount_90d` | Total sales volume in US dollars recorded over the preceding 90 days. |
| `results[].interested_buyer_90d_count` | Count of prospective buyers interacting with the seller in the last 90 days. |
| `results[].on_time_delivery_rate` | Percentage of shipments dispatched within the agreed timeframe. |
| `results[].repurchase_rate` | Percentage of customers placing repeat orders with the supplier. |
| `results[].is_verified` | Indicates whether an independent third party inspected and verified the supplier. |
| `results[].factory_area_m2` | Total manufacturing floor space measured in square meters. |

### Notes

- The category_id parameter accepts a numeric string representing a leaf category.
- The rank_type parameter accepts best_sellers (default, sorted by 90-day sales) or most_popular (sorted by 90-day buyers).
- Setting limit trims the response length to the specified number of records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/top-suppliers.json`](../../../catalog/models/alibaba-com/top-suppliers.json) · Store page: https://www.sandbase.ai/model/alibaba-com/top-suppliers
