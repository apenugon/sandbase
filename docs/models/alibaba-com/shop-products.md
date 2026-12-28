# Alibaba.com Seller Store Products API: pricing, parameters and code examples

`alibaba-com/shop-products` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fshop-products#inspect)

**Price:** $0.020729 per run in this example (actual price may vary) · **Modes:** sync

List products listed in a specific Alibaba.com seller store using the shop subdomain or URL. Results provide product identifiers, pricing ranges, order minimums, and images.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.020729 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.020729)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fshop-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fshop-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/shop-products", "shop_id": "gzsaiboro"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/shop-products', {'shop_id': 'gzsaiboro'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/shop-products", {
  "shop_id": "gzsaiboro"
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
	result, err := c.Run(ctx, "alibaba-com/shop-products", sandbase.Params{
		"shop_id": "gzsaiboro",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/shop-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search…  |
| `shop_id` | string | yes | The seller's store subdomain, such as gzsaiboro for gzsaiboro.en.alibaba.com (a store at xxx.trustpass.alibaba.com is written xxx.trustpass), as found in shop_id on product and seller rows, or a store link. The numeric…  |
| `group_id` | string |  | A product group of the store, the id of an entry in product_groups on shop_info; without it, all products. Give group_id or keyword, not both.  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |

## Details

This endpoint returns product listings from an individual Alibaba.com store, sorted with newest items first and 16 items per page. Requests require a seller store subdomain or store link, with optional filtering by product category group or English search terms. Successive pages are retrieved using cursor tokens.

### Use cases

- Cataloging inventory from target suppliers to track inventory additions over time.
- Monitoring minimum order quantities and wholesale price tiers across a vendor's catalog.
- Extracting product images and descriptions for competitor supplier benchmarking.
- Filtering a supplier's merchandise by keyword to evaluate their offerings in specific niches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/shop-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "gzsaiboro"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | The seller's store subdomain, such as gzsaiboro for gzsaiboro.en.alibaba.com (a store at xxx.trustpass.alibaba.com is written xxx.trustpass), as found in shop_id on product and seller rows, or a store link. The numeric company_id is not accepted here. |
| `group_id` | string | No | A product group of the store, the id of an entry in product_groups on shop_info; without it, all products. Give group_id or keyword, not both. |
| `keyword` | string | No | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search one store on shop_products, and an optional filter on buying_requests. |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_products",
  "count": 16,
  "next_page_token": "pt1.eiS1KTStlyJlgHI2cxO8U9O3ueJ8Pphlb1GeZfs9LUI5fFpRkOXrn6tLFmbbxyLv8sehymnIBgNHc1HJEETHR2-FN3bjzhDDqURfFkD5qqQwejFeHrBuI_jVt_UvkDlipBlDmfr0wlhruTkKGmItolI-R...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "collected_at": "2026-12-27T09:02:08+00:00",
      "currency": "USD",
      "group_id": "967685398",
      "half_year_sales_count": 0,
      "id": "1602069300875",
      "image_urls": [
        "https://sc04.alicdn.com/kf/H39dc9a54aefa4add8c7c65bdb4feee18K/INS-Style-Polka-Dot-Floral-Magnetic-Phone.jpg"
      ],
      "is_ready_to_ship": true,
      "min_order_quantity": 20,
      "min_order_quantity_label": "20 pieces",
      "platform": "alibaba_intl",
      "price": 2.03,
      "price_label": "$2.03-2.11",
      "price_max": 2.11,
      "price_min": 2.03,
      "rank": 1,
      "title": "INS Style Polka Dot Floral Magnetic Phone Case for iPhone 17 18 13 14 15 16 Pro Shockproof Protective Stylish Luxury Cover",
      "unit": "piece",
      "url": "https://www.alibaba.com/product-detail/INS-Style-Polka-Dot-Floral-Magnetic_1602069300875.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token passed into page_token to fetch the next batch of items. |
| `pagination.has_more` | Indicates whether additional pages of products exist for the query. |
| `results[].id` | Unique product identifier. |
| `results[].title` | Full title of the product listing. |
| `results[].price` | Base unit price in the reported currency. |
| `results[].price_label` | Formatted price range string showing minimum and maximum price boundaries. |
| `results[].min_order_quantity` | Lowest item count required to place an order. |
| `results[].is_ready_to_ship` | State showing whether the item is in stock and prepared for direct dispatch. |
| `results[].image_urls[]` | Direct URL for a product image. |

### Notes

- shop_id accepts store subdomains (such as gzsaiboro or xxx.trustpass), full store URLs, or identifiers from product rows, but does not accept numeric company IDs.
- Narrow listings by either group_id or keyword, but do not provide both parameters in the same request.
- Each request returns 16 products; pass next_page_token into page_token to fetch following pages until next_page_token is absent.

### Pricing

$0.020729 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/shop-products.json`](../../../catalog/models/alibaba-com/shop-products.json) · Store page: https://www.sandbase.ai/model/alibaba-com/shop-products
