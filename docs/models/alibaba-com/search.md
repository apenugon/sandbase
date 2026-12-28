# Alibaba.com Product Search API: pricing, parameters and code examples

`alibaba-com/search` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fsearch#inspect)

**Price:** $0.002958 per run in this example (actual price may vary) · **Modes:** sync

Search products on Alibaba.com using English keywords and optional attributes like price, minimum order quantity, or supplier verification. Returns 48 matching items per page with pricing tiers, supplier details, and product metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002958 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002958)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/search", "keyword": "yoga mat"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/search', {'keyword': 'yoga mat'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/search", {
  "keyword": "yoga mat"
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
	result, err := c.Run(ctx, "alibaba-com/search", sandbase.Params{
		"keyword": "yoga mat",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of results: relevance (default) on every list that sorts; popular (sales in the last 180 days, highest first) on search and category_products; newest (latest posted first) on buying_requests.  |
| `keyword` | string | yes | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search…  |
| `max_price` | string |  | Highest product price, in USD.  |
| `min_price` | string |  | Lowest product price, in USD.  |
| `has_sample` | string |  | Pass true to keep only products that offer samples.  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |
| `category_id` | string |  | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |
| `has_promotion` | string |  | Pass true to keep only products on promotion; their rows carry the promotion price, discount and sale dates.  |
| `is_guaranteed` | string |  | Pass true to keep only products with the on-time dispatch guarantee (Guaranteed).  |
| `shop_rating_min` | string |  | Keep sellers whose store rating out of 5 is at least this; the platform's steps on supplier_search are 4, 4.5 and 5.  |
| `shop_is_verified` | string |  | Pass true to keep only Verified sellers (factory inspected).  |
| `delivery_days_max` | integer |  | Keep products that can arrive within this many days from today; the platform's steps are 18, 24 and 30, and smaller values often return nothing.  |
| `shop_country_code` | string |  | Keep sellers in this country, as a two-letter code such as CN, US, IN or VN. Any two-letter ISO 3166-1 country code is accepted.  |
| `shop_certification` | string |  | Keep sellers holding this management system certificate, such as ISO, BSCI, SEDEX or FSC.  |
| `product_certification` | string |  | Keep products, or on supplier_search sellers, with this product certificate, such as CE, FCC, RoHS or UKCA.  |
| `min_order_quantity_max` | integer |  | Keep products whose minimum order is at most this many units, such as 10 for small batches.  |
| `min_order_quantity_min` | integer |  | Keep products whose minimum order is at least this many units.  |
| `local_stock_country_code` | string |  | Keep products with local stock in this country, as a two-letter code. Countries with local stock: US, MX, DE, FR, ES, IT, PL, NL, HU. Other countries usually return an empty list.  |

## Details

This endpoint returns paginated wholesale listings matching an English keyword search on Alibaba.com. Each item provides unit prices, minimum order quantities, quantity pricing tiers, and seller credentials such as verification flags and ratings. Filter criteria allow narrowing by price bounds, supplier country, certifications, and delivery windows.

### Use cases

- Find wholesale suppliers that meet specific minimum order quantity thresholds.
- Compare volume-based pricing tiers across multiple product manufacturers.
- Screen potential suppliers by store rating, verification status, and factory certifications.
- Monitor competitive product pricing and recent order volumes within specific categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "yoga mat"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search one store on shop_products, and an optional filter on buying_requests. |
| `category_id` | string | No | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
| `delivery_days_max` | integer | No | Keep products that can arrive within this many days from today; the platform's steps are 18, 24 and 30, and smaller values often return nothing. |
| `has_promotion` | string | No | Pass true to keep only products on promotion; their rows carry the promotion price, discount and sale dates. |
| `has_sample` | string | No | Pass true to keep only products that offer samples. |
| `is_guaranteed` | string | No | Pass true to keep only products with the on-time dispatch guarantee (Guaranteed). |
| `local_stock_country_code` | string | No | Keep products with local stock in this country, as a two-letter code. Countries with local stock: US, MX, DE, FR, ES, IT, PL, NL, HU. Other countries usually return an empty list. |
| `max_price` | string | No | Highest product price, in USD. |
| `min_order_quantity_max` | integer | No | Keep products whose minimum order is at most this many units, such as 10 for small batches. |
| `min_order_quantity_min` | integer | No | Keep products whose minimum order is at least this many units. |
| `min_price` | string | No | Lowest product price, in USD. |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |
| `product_certification` | string | No | Keep products, or on supplier_search sellers, with this product certificate, such as CE, FCC, RoHS or UKCA. |
| `shop_certification` | string | No | Keep sellers holding this management system certificate, such as ISO, BSCI, SEDEX or FSC. |
| `shop_country_code` | string | No | Keep sellers in this country, as a two-letter code such as CN, US, IN or VN. Any two-letter ISO 3166-1 country code is accepted. |
| `shop_is_verified` | string | No | Pass true to keep only Verified sellers (factory inspected). |
| `shop_rating_min` | string | No | Keep sellers whose store rating out of 5 is at least this; the platform's steps on supplier_search are 4, 4.5 and 5. |
| `sort` | string | No | Order of results: relevance (default) on every list that sorts; popular (sales in the last 180 days, highest first) on search and category_products; newest (latest posted first) on buying_requests. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 48,
  "next_page_token": "pt1.2ghfffRvye49lgUi5nePk09bUi9mVI-ivRg39ZGR7ovLVM0GBO3JsRKF9UcpTM71mka8BYHB4GSg4LIji9DArXjHrXdzmG8vgMiwZdYpuK6KUbpWwb8d5XmkuZ3mgMt9wF8aMTtcWa_EouIbJx4SBZMnr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "category_id": "201273273",
      "category_name": "Yoga Mats",
      "certification_names": [],
      "collected_at": "2026-12-27T09:01:57+00:00",
      "company_id": "282993354",
      "currency": "USD",
      "id": "1601617846699",
      "image_urls": [
        "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"
      ],
      "is_guaranteed": false,
      "is_sponsored": true,
      "main_video_id": "6000314874420",
      "min_order_quantity": 300,
      "min_order_quantity_label": "300 pieces",
      "platform": "alibaba_intl",
      "price": 2.65,
      "price_label": "$2.65-2.90",
      "price_max": 2.9,
      "price_min": 2.65,
      "price_tiers": [
        {
          "max_quantity": 499,
          "min_quantity": 300,
          "price": 2.9,
          "price_label": "$2.90"
        }
      ],
      "rank": 1,
      "sales_count": 2,
      "sales_count_label": "2 sold",
      "seller_id": "2217022117188",
      "shop_country_code": "CN",
      "shop_employee_count": 10,
      "shop_half_year_order_count": 81,
      "shop_half_year_sales_amount_label": "220,000+",
      "shop_id": "shengdeproduct",
      "shop_inspection_company": "SGS",
      "shop_is_gold_supplier": true,
      "shop_is_verified": true,
      "shop_join_years": 4,
      "shop_main_products": [
        "Yoga Mat"
      ],
      "shop_name": "Fuqing Shengde Ruibo Technology Co., Ltd.",
      "shop_rating": 4.6,
      "shop_response_rate": 97.5,
      "shop_review_count": 11,
      "shop_url": "https://shengdeproduct.en.alibaba.com/",
      "title": "SHENGDE Wholesale High Quality Eco Friendly Foldable Kids Non Slip Double Sided Travel Fitness Workouts Trendy TPE Yoga Mat",
      "unit": "piece"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier for the product listing. |
| `results[].title` | The full product title as listed by the supplier. |
| `results[].price_min` | The lowest available unit price in USD. |
| `results[].price_max` | The highest available unit price in USD across quantity tiers. |
| `results[].price_tiers[]` | The list of quantity breaks and their associated unit prices. |
| `results[].min_order_quantity` | The smallest number of units required for an order. |
| `results[].sales_count` | The number of units sold over the trackable period. |
| `results[].shop_name` | The registered corporate name of the seller's storefront. |
| `results[].shop_is_verified` | Indicates whether the seller has passed on-site factory inspection. |
| `next_page_token` | The cursor token needed to fetch the subsequent page of search results. |

### Notes

- Responses contain 48 product records per page.
- Pass the next_page_token value into the page_token parameter with unchanged filters to access the next page of results.
- Delivery day filtering works on platform steps of 18, 24, and 30 days; lower numbers often yield no results.
- Country filters use standard two-letter ISO 3166-1 codes such as CN, US, or VN.

### Pricing

$0.002958 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/search.json`](../../../catalog/models/alibaba-com/search.json) · Store page: https://www.sandbase.ai/model/alibaba-com/search
