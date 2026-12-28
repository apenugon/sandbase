# Alibaba.com Category Products API: pricing, parameters and code examples

`alibaba-com/category-products` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fcategory-products#inspect)

**Price:** $0.039729 per run in this example (actual price may vary) · **Modes:** sync

List products under a specific Alibaba.com category ID without using keyword queries. Filter results by price range, minimum order quantity, seller certifications, and delivery speed.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.039729 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.039729)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/category-products", "category_id": "380230"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/category-products', {'category_id': '380230'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/category-products", {
  "category_id": "380230"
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
	result, err := c.Run(ctx, "alibaba-com/category-products", sandbase.Params{
		"category_id": "380230",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of results: relevance (default) on every list that sorts; popular (sales in the last 180 days, highest first) on search and category_products; newest (latest posted first) on buying_requests.  |
| `max_price` | string |  | Highest product price, in USD.  |
| `min_price` | string |  | Lowest product price, in USD.  |
| `has_sample` | string |  | Pass true to keep only products that offer samples.  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |
| `category_id` | string | yes | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |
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

This endpoint returns paginated product listings for any category ID on Alibaba.com, delivering 48 items per page. Callers provide a category identifier and can apply filters for pricing, minimum order quantities, verified seller status, and shipping speeds. Each result contains pricing tiers, product identifiers, imagery, and supplier store metrics.

### Use cases

- Track catalog assortment and tiered wholesale pricing across specific product categories.
- Identify high-volume items by sorting category listings by 180-day sales count.
- Filter category inventory to locate verified suppliers offering low minimum order quantities.
- Monitor competitor product listings, promotional discounts, and active sales campaigns within a niche.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "380230"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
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
  "action": "category_products",
  "count": 48,
  "next_page_token": "pt1.JdKN0frk3uwJR13wYNWGg4fT0psZ1uq7SoieMjbgZnVU3RXbQluUgj0VXvY-WKh4kD9pO2Tgf6FjjAZBhfyKz6fsHaw6aMTigB5N99yFchGtyPxs76iM5e8NZ2W3_RLSuA_1woTgPFyG3tBw_UBbFqPD5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "category_id": "380230",
      "category_name": "Mobile Phone Cases",
      "certification_names": [],
      "collected_at": "2026-12-27T09:01:57+00:00",
      "company_id": "292913719",
      "currency": "USD",
      "id": "1601936585242",
      "image_urls": [
        "https://s.alicdn.com/@sc04/kf/Hf3818cb6f9d342ccb1075709622bb71d9.png"
      ],
      "is_guaranteed": false,
      "is_sponsored": true,
      "min_order_quantity": 1,
      "min_order_quantity_label": "1 unit",
      "platform": "alibaba_intl",
      "price": 399,
      "price_label": "$399-499",
      "price_max": 499,
      "price_min": 399,
      "price_tiers": [
        {
          "max_quantity": 9,
          "min_quantity": 1,
          "price": 499,
          "price_label": "$499"
        }
      ],
      "rank": 1,
      "seller_id": "2500001956344",
      "shop_country_code": "CN",
      "shop_id": "fscongpan",
      "shop_is_gold_supplier": true,
      "shop_is_verified": false,
      "shop_join_years": 1,
      "shop_main_products": [
        "Smartphone"
      ],
      "shop_name": "Foshan Congpan Trading Co., Ltd.",
      "shop_rating": 3.1,
      "shop_response_rate": 95.5,
      "shop_review_count": 41,
      "shop_url": "https://fscongpan.en.alibaba.com/",
      "title": "17 Pro Max Factory Hot Selling 7.3 Inch  Smartphone Deca Core Cpu 108mp Rear Camera HD Amoled 120hz 5G/LTE Android 14",
      "unit": "unit",
      "url": "https://www.alibaba.com/product-detail/17-Pro-Max-Factory-Hot-Selling_1601936585242.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token to request the subsequent page of category results. |
| `results[].id` | Unique numeric product identifier on the platform. |
| `results[].title` | Full title and specification text of the product listing. |
| `results[].price` | Lowest base price available for the item in USD. |
| `results[].price_tiers[].min_quantity` | Minimum unit threshold required to unlock the associated tiered price. |
| `results[].min_order_quantity` | Smallest allowable order volume required by the supplier. |
| `results[].sales_count` | Total count of units sold over the recorded period. |
| `results[].shop_name` | Registered business or store name of the supplier. |
| `results[].shop_is_verified` | Flag indicating whether the supplier has completed an onsite factory inspection. |
| `results[].image_urls[]` | Direct URLs for the gallery images displayed on the product listing. |

### Notes

- Each page yields up to 48 products; advance through pages by passing the returned next_page_token into page_token on the following call.
- Input category_id must be a digit string obtained from category listings, product details, or search responses.
- The delivery_days_max parameter accepts values aligned with platform intervals of 18, 24, or 30 days; lower counts typically return zero items.
- When filtering by local_stock_country_code, supported values include US, MX, DE, FR, ES, IT, PL, NL, and HU.

### Pricing

$0.039729 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/category-products.json`](../../../catalog/models/alibaba-com/category-products.json) · Store page: https://www.sandbase.ai/model/alibaba-com/category-products
