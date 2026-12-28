# 1688 Dropshipping Product Picks API: pricing, parameters and code examples

`1688/dropship-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fdropship-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search and list dropshipping products on 1688 by keyword or category ID with recent sales volume, fulfillment rates, and supplier metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fdropship-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fdropship-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/dropship-products", "keyword": "保温杯"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/dropship-products', {'keyword': '保温杯'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/dropship-products", {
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
	result, err := c.Run(ctx, "1688/dropship-products", sandbase.Params{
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

Same call via the path form: `POST /v1/api/1688/dropship-products` with the body above minus `model`.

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

This endpoint returns 1688 dropshipping items along with unit prices in CNY, recent sales trends, logistics metrics, and supplier rankings. Requests require a Chinese keyword, a category ID, or both. You can narrow results by price, sales thresholds, and tag filters, then advance through pages using pagination tokens.

### Use cases

- Find trending wholesale items based on 7-day and 30-day dropship order counts.
- Identify suppliers with high 24-hour and 48-hour pickup rates for reliable fulfillment.
- Compare dropship unit prices against sales velocity to source profitable products.
- Filter merchandise compatible with specific encrypted waybill platforms like Taobao, Douyin, or Pinduoduo.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/dropship-products" \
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
  "action": "dropship_products",
  "count": 50,
  "next_page_token": "pt1.72AKm5RUEdoGo2uxjWnDuHEGMp5Z9GGls0UM9Ga3JgVYDtm9Nsu3eU09hVN7MJCiHOeTchL90X6S1rm-EqUqGFJ8l1WPJLGdLbCnl0-1CQeDpcGbEqr9oKj_hiK5QsBgCzE8kdwqIekpwf7Pi7mHx4S1d...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:45:01+00:00",
      "currency": "CNY",
      "distributor_listing_count": 900,
      "distributor_listing_count_estimated": true,
      "distributor_listing_count_label": "900+",
      "dropship_hot_value": 2318,
      "dropship_sales_30d_count": 9990,
      "dropship_sales_30d_count_label": "9k+",
      "dropship_sales_30d_trend": [
        84
      ],
      "dropship_sales_7d_count": 3000,
      "dropship_sales_7d_count_estimated": true,
      "dropship_sales_7d_count_label": "3k+",
      "encrypted_waybill_platforms": [
        {
          "code": "thyny",
          "name": "淘宝(菜鸟)"
        }
      ],
      "expected_ship_within_hours": 6,
      "frequent_courier_name": "中通快递",
      "has_24h_pickup_guarantee": false,
      "has_48h_pickup_guarantee": true,
      "has_pay_later": true,
      "high_experience_score_platforms": [
        "淘宝"
      ],
      "high_logistics_score_platforms": [
        "淘宝"
      ],
      "id": "981756275319",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01oJcrHZ1H2BsEwWgNS_!!2216020030699-0-cib.jpg"
      ],
      "is_dropship_free_shipping": false,
      "is_strength_merchant": false,
      "is_super_factory": false,
      "listed_at": "2025-10-05T03:03:37+00:00",
      "material_pack_status": "supported",
      "pickup_within_24h_rate": 94.2,
      "pickup_within_48h_rate": 100,
      "platform": "1688",
      "price": 3.15,
      "quality_refund_rate": 0,
      "rank": 1,
      "seller_category_rank": {
        "category_name": "饮水用具",
        "rank": 6
      },
      "seller_user_id": "2218129906483",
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
| `results[].title` | Product listing title in Chinese. |
| `results[].price` | Dropship unit price in Chinese Yuan (CNY). |
| `results[].dropship_sales_30d_count` | Total dropship units ordered over the preceding 30 days. |
| `results[].dropship_sales_30d_trend[]` | Sequential data points reflecting the 30-day dropship sales trend. |
| `results[].pickup_within_24h_rate` | Percentage of packages handed over to the courier within 24 hours, from 0 to 100. |
| `results[].encrypted_waybill_platforms[].name` | Name of the e-commerce logistics platform supported for encrypted shipping labels. |
| `results[].frequent_courier_name` | Primary courier service used by the supplier to dispatch shipments. |
| `next_page_token` | Pagination token to provide as page_token in the next request to fetch subsequent items. |

### Notes

- Provide keyword, category_id, or both; keywords must be in Chinese text up to 60 characters without punctuation symbols like & = < > " or \.
- Each page returns 50 products up to a ceiling of 200 pages; pass next_page_token directly into page_token while keeping other parameters identical.
- All prices are reported in Chinese Yuan (CNY), and rate metrics represent percentages between 0 and 100.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/dropship-products.json`](../../../catalog/models/1688/dropship-products.json) · Store page: https://www.sandbase.ai/model/1688/dropship-products
