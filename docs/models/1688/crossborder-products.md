# 1688 Cross-Border Product Pool API: pricing, parameters and code examples

`1688/crossborder-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fcrossborder-products#inspect)

**Price:** $0.019791 per run in this example (actual price may vary) · **Modes:** sync

List cross-border wholesale products from 1688 with prices, minimum order quantities, and supplier metrics. Filter items by category ID and cross-border attributes or sort by price and sales volume.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcrossborder-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcrossborder-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/crossborder-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/crossborder-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/crossborder-products", {});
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
	result, err := c.Run(ctx, "1688/crossborder-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/crossborder-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order: default (used when left out), price_asc, price_desc, sales_desc or sales_asc.  |
| `filters` | string |  | Up to 12 cross-border filter IDs, comma-separated or as an array, such as FEATURED_SOURCE:AMAZON_HOT,COUNTRY_CERTIFICATION:CE.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 30 products per page, at most 2,000 for one set of…  |
| `category_id` | string |  | A 1688 category ID, top level or finest, such as 201547801.  |

## Details

This API returns cross-border product listings from 1688, including unit prices in CNY, sales figures, shipping speed labels, and shop ratings. Queries accept optional category IDs, feature filter tags, and sort rules. Results return up to 30 items per page with a token for sequential navigation.

### Use cases

- Identify high-volume wholesale items suitable for international retail catalogs.
- Evaluate supplier fulfillment speeds and 30-day customer repurchase rates across categories.
- Compare factory unit prices and minimum order requirements for specific export items.
- Track trending products and certified source manufacturers on 1688.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/crossborder-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A 1688 category ID, top level or finest, such as 201547801. |
| `filters` | string | No | Up to 12 cross-border filter IDs, comma-separated or as an array, such as FEATURED_SOURCE:AMAZON_HOT,COUNTRY_CERTIFICATION:CE. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 30 products per page, at most 2,000 for one set of conditions; each page counts as one call. |
| `sort` | string | No | Sort order: default (used when left out), price_asc, price_desc, sales_desc or sales_asc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "crossborder_products",
  "count": 30,
  "next_page_token": "pt1.zCMtCQ2D4fAvYSrJqb7AIa7ClY_V_P31O1LZf0ISXLMMjdnw-zOP4vC9pTbUpiaT_hk0sC0pgRK3NfXA-B2ZRhSJGL4zT4OvxBTLkoZdi0VKq0Swk2p4L6-qnEPeHdjZIkff7ZtPtNiSmVLoNXMHRCANM...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:02+00:00",
      "currency": "CNY",
      "id": "1092855963534",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01DYZbT4bYTWD2R3rs_!!2222488335992-0-cib.jpg"
      ],
      "is_weight_dimension_calibrated": true,
      "listed_at": "2026-10-25",
      "min_order_quantity": 5,
      "pickup_within_48h_rate": 100,
      "platform": "1688",
      "price": 0.08,
      "rank": 1,
      "repurchase_30d_rate": 41,
      "sales_count": 100000,
      "sales_count_estimated": true,
      "sales_count_label": "10万+",
      "seller_login_id": "三摩指店家",
      "seller_member_id": "b2b-22224883359921c984",
      "selling_points": [
        "先采后付"
      ],
      "shipping_time_label": "10h发货",
      "shop_name": "三摩指科技(惠州)有限公司",
      "shop_rating": 4,
      "title": "跨境牛皮纸果冻胶贴穿戴甲工具包假指甲贴套装无痕贴片胶美甲",
      "trust_pass_years": 1,
      "url": "https://detail.1688.com/offer/1092855963534.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on 1688. |
| `results[].title` | Full title of the product listing. |
| `results[].price` | Unit price of the item denominated in Chinese Yuan (CNY). |
| `results[].min_order_quantity` | Minimum unit count required for an order. |
| `results[].sales_count` | Numerical sales count for the product. |
| `results[].pickup_within_48h_rate` | Percentage of orders picked up for delivery within 48 hours, from 0 to 100. |
| `results[].repurchase_30d_rate` | Percentage of customers who placed repeat orders within 30 days, from 0 to 100. |
| `results[].shop_name` | Registered name of the seller or manufacturing company. |
| `next_page_token` | Pagination token required to fetch the next set of 30 products. |

### Notes

- Each page returns 30 items, and a single query retrieves a maximum of 2,000 products across all pages.
- Pass the received next_page_token value into page_token on subsequent calls with all other parameters identical.
- The filters parameter accepts up to 12 cross-border filter tags separated by commas.
- All monetary values use Chinese Yuan (CNY), and rate values represent percentages from 0 to 100.

### Pricing

$0.019791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/crossborder-products.json`](../../../catalog/models/1688/crossborder-products.json) · Store page: https://www.sandbase.ai/model/1688/crossborder-products
