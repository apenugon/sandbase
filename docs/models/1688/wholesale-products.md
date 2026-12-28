# 1688 Wholesale Product Picks API: pricing, parameters and code examples

`1688/wholesale-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fwholesale-products#inspect)

**Price:** $0.007603 per run in this example (actual price may vary) · **Modes:** sync

Search and list wholesale product picks on 1688 by keyword or category ID with sales volumes, quality scores, and seller rankings. Filter results by price range, dropship sales volume, and specific tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007603 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007603)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fwholesale-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fwholesale-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/wholesale-products", "keyword": "保温杯"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/wholesale-products', {'keyword': '保温杯'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/wholesale-products", {
  "keyword": "保温杯"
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
	result, err := c.Run(ctx, "1688/wholesale-products", sandbase.Params{
		"keyword": "保温杯",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/wholesale-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order: default (used when left out), price_asc, price_desc, dropship_sales_30d (most dropship units in 30 days first), dropship_sales_7d (most in 7 days first) or newest.  |
| `filters` | string |  | Up to 12 filter_id values from tag_filters of dropship_filters, comma-separated or as an array, such as auction_tags:2283330,industry_offer_tags:441218.  |
| `keyword` | string |  | Search words in Chinese. Up to 60 characters, without & = < > " or \. Give keyword, category_id or both.  |
| `max_price` | string |  | Highest dropship price in yuan; one end alone is fine.  |
| `min_price` | string |  | Lowest dropship price in yuan, up to two decimals; one end alone is fine.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 50 products per page, at most 200 pages; each page counts as…  |
| `category_id` | string |  | A finest-level category_id (one without children) from the categories tree of dropship_filters. Give keyword, category_id or both.  |
| `dropship_sales_7d_count_max` | integer |  | Highest dropship units in the last 7 days, a whole number; one end alone is fine.  |
| `dropship_sales_7d_count_min` | integer |  | Lowest dropship units in the last 7 days, a whole number; one end alone is fine.  |
| `dropship_sales_30d_count_max` | integer |  | Highest dropship units in the last 30 days, a whole number; one end alone is fine.  |
| `dropship_sales_30d_count_min` | integer |  | Lowest dropship units in the last 30 days, a whole number; one end alone is fine.  |
| `shop_dropship_sales_7d_count_max` | integer |  | Highest the shop's dropship units in the last 7 days, a whole number; one end alone is fine.  |
| `shop_dropship_sales_7d_count_min` | integer |  | Lowest the shop's dropship units in the last 7 days, a whole number; one end alone is fine.  |
| `shop_dropship_sales_30d_count_max` | integer |  | Highest the shop's dropship units in the last 30 days, a whole number; one end alone is fine.  |
| `shop_dropship_sales_30d_count_min` | integer |  | Lowest the shop's dropship units in the last 30 days, a whole number; one end alone is fine.  |

## Details

This endpoint returns selected wholesale products from 1688 matching a Chinese search keyword, category ID, or both. Each result includes monthly sales, recent dropship volume, repurchase rates, fulfillment performance, and seller quality metrics. Results are paginated at 50 items per call.

### Use cases

- Identify high-volume dropshipping items by filtering for recent 30-day unit sales.
- Benchmark supplier reliability using 24-hour pickup rates, quality scores, and repurchase percentages.
- Monitor category leaders across specific wholesale niches such as drinkware or apparel.
- Filter catalog items within set price boundaries to maintain target resale margins.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/wholesale-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "保温杯"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A finest-level category_id (one without children) from the categories tree of dropship_filters. Give keyword, category_id or both. |
| `dropship_sales_30d_count_max` | integer | No | Highest dropship units in the last 30 days, a whole number; one end alone is fine. |
| `dropship_sales_30d_count_min` | integer | No | Lowest dropship units in the last 30 days, a whole number; one end alone is fine. |
| `dropship_sales_7d_count_max` | integer | No | Highest dropship units in the last 7 days, a whole number; one end alone is fine. |
| `dropship_sales_7d_count_min` | integer | No | Lowest dropship units in the last 7 days, a whole number; one end alone is fine. |
| `filters` | string | No | Up to 12 filter_id values from tag_filters of dropship_filters, comma-separated or as an array, such as auction_tags:2283330,industry_offer_tags:441218. |
| `keyword` | string | No | Search words in Chinese. Up to 60 characters, without & = < > " or \. Give keyword, category_id or both. |
| `max_price` | string | No | Highest dropship price in yuan; one end alone is fine. |
| `min_price` | string | No | Lowest dropship price in yuan, up to two decimals; one end alone is fine. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 50 products per page, at most 200 pages; each page counts as one call. |
| `shop_dropship_sales_30d_count_max` | integer | No | Highest the shop's dropship units in the last 30 days, a whole number; one end alone is fine. |
| `shop_dropship_sales_30d_count_min` | integer | No | Lowest the shop's dropship units in the last 30 days, a whole number; one end alone is fine. |
| `shop_dropship_sales_7d_count_max` | integer | No | Highest the shop's dropship units in the last 7 days, a whole number; one end alone is fine. |
| `shop_dropship_sales_7d_count_min` | integer | No | Lowest the shop's dropship units in the last 7 days, a whole number; one end alone is fine. |
| `sort` | string | No | Sort order: default (used when left out), price_asc, price_desc, dropship_sales_30d (most dropship units in 30 days first), dropship_sales_7d (most in 7 days first) or newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "wholesale_products",
  "count": 50,
  "next_page_token": "pt1.pox9gdLK1BqXUryGNoHpqppzCO-QBvmWs5eB_yWDivLuMz6MfVZDnHkeXkZybOiKcF-dzrIK_vJt_ke9BUryeQSKhQ5X-2ydpjLtJGJRb3SSIy3VnW1YvhZM1nQVGeF5h7crdEu6kOIxmnxGbnCbTHgJx...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:45:09+00:00",
      "currency": "CNY",
      "dropship_hot_value": 2318,
      "dropship_sales_30d_count": 9000,
      "dropship_sales_30d_count_estimated": true,
      "dropship_sales_30d_count_label": "9k+",
      "encrypted_waybill_platforms": [
        {
          "code": "thyny",
          "name": "淘宝(菜鸟)"
        }
      ],
      "has_pay_later": true,
      "has_pickup_guarantee": true,
      "id": "981756275319",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01oJcrHZ1H2BsEwWgNS_!!2216020030699-0-cib.jpg"
      ],
      "is_dropship_free_shipping": false,
      "is_strength_merchant": false,
      "is_super_factory": false,
      "listed_at": "2025-10-05T03:03:37+00:00",
      "monthly_sales_count": 400,
      "monthly_sales_count_estimated": true,
      "monthly_sales_count_label": "400+",
      "pickup_within_24h_rate": 94.2,
      "pickup_within_48h_rate": 100,
      "platform": "1688",
      "price": 3.15,
      "quality_score": 3.8,
      "quality_scores": {
        "consultation": 3.5,
        "dispute": 4,
        "logistics": 4,
        "product": 3,
        "return": 4
      },
      "rank": 1,
      "repurchase_rate": 48,
      "seller_category_rank": {
        "category_name": "饮水用具",
        "rank": 6
      },
      "seller_user_id": "2218129906483",
      "service_tags": [
        "48小时晚揽必赔"
      ],
      "shop_name": "义乌市德翘贸易有限公司",
      "title": "爆款316不锈钢加厚便携保温杯简约家用茶水分离大容量便携水壶",
      "trust_pass_years": 3,
      "url": "https://detail.1688.com/offer/981756275319.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique offer identifier for the product. |
| `results[].title` | The product title in Chinese. |
| `results[].price` | The product wholesale price in CNY. |
| `results[].dropship_sales_30d_count` | The number of dropship units ordered in the last 30 days. |
| `results[].repurchase_rate` | The percentage of buyers who reordered from this seller, between 0 and 100. |
| `results[].pickup_within_24h_rate` | The percentage of orders picked up by logistics carriers within 24 hours. |
| `results[].quality_score` | The composite seller quality score on a scale up to 5. |
| `results[].seller_category_rank.rank` | The seller's numerical rank within their primary category. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of results. |

### Notes

- Provide keyword, category_id, or both; keywords must be in Chinese and up to 60 characters without special characters.
- Responses deliver 50 products per page up to a maximum of 200 pages.
- For pagination, pass the returned next_page_token value into page_token on subsequent calls with all other parameters unchanged.
- Prices are denominated in Chinese Yuan (CNY), and rate metrics such as repurchase_rate are percentages from 0 to 100.

### Pricing

$0.007603 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/wholesale-products.json`](../../../catalog/models/1688/wholesale-products.json) · Store page: https://www.sandbase.ai/model/1688/wholesale-products
