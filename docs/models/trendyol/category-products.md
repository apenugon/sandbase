# Trendyol Category and Brand Products API: pricing, parameters and code examples

`trendyol/category-products` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fcategory-products#inspect)

**Price:** $0.015166 per run in this example (actual price may vary) · **Modes:** sync

List products from a specific Trendyol category, brand, or both, sorted by best sellers by default.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015166 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015166)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/category-products", "category_id": "164462"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/category-products', {'category_id': '164462'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/category-products", {
  "category_id": "164462"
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
	result, err := c.Run(ctx, "trendyol/category-products", sandbase.Params{
		"category_id": "164462",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: default, price_asc, price_desc, best_seller, most_rated or newest. category_products defaults to best_seller.  |
| `brand_id` | string |  | A brand number such as 101470 (Apple): the value_id of a brand row in search_facets, or web_brand_id in product_detail.  |
| `max_price` | string |  | Highest price in Turkish lira, 0 or more.  |
| `min_price` | string |  | Lowest price in Turkish lira, 0 or more.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `category_id` | string |  | A category number such as 164462: the id on categories rows, the value_id of a category row in search_facets, or web_category_id in product_detail. In category_products give this, brand_id or both.  |

## Details

This endpoint returns product listings for a specified category ID, brand ID, or a combination of both on Trendyol. Results provide product identifiers, prices in Turkish lira, review statistics, stock status, and seller attributes. Callers can filter results by price thresholds and specify alternative sorting orders.

### Use cases

- Monitor catalog pricing and discounts across specific product categories.
- Track top-selling items for a target brand over time.
- Filter catalog offerings using minimum and maximum price thresholds.
- Identify official sellers and high-rated items within a category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "164462"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `brand_id` | string | No | A brand number such as 101470 (Apple): the value_id of a brand row in search_facets, or web_brand_id in product_detail. |
| `category_id` | string | No | A category number such as 164462: the id on categories rows, the value_id of a category row in search_facets, or web_category_id in product_detail. In category_products give this, brand_id or both. |
| `max_price` | string | No | Highest price in Turkish lira, 0 or more. |
| `min_price` | string | No | Lowest price in Turkish lira, 0 or more. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order: default, price_asc, price_desc, best_seller, most_rated or newest. category_products defaults to best_seller. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_products",
  "count": 36,
  "next_page_token": "pt1.azz35RgLE0TDKhZD8L5xk7LpmmuEgGdhYs2FLzborGOlO4h99Vx-EmwY04ALYXTMX-7SdjWc8GH6jVINGWGRdDqd1arXr_XgaAI4LlGMmqG9FTIRruFGEDb2uCQaXAGAQp9gjDO0VPDOQRC5TLOHcwqbO...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "brand_id": "1617",
      "brand_name": "Apple",
      "category_id": "5473",
      "category_name": "IOS Cep Telefonları",
      "collected_at": "2026-12-27T08:46:05+00:00",
      "currency": "TRY",
      "id": "1198082308",
      "image_url": "https://cdn.dsmcdn.com/mnresize/400/-/ty2003/prod/QC_ENRICHMENT/20261101/12/2f93aff4-6cfd-340c-8694-386ddc0b9316/1_org_zoom.jpg",
      "image_urls": [
        "https://cdn.dsmcdn.com/mnresize/400/-/ty2003/prod/QC_ENRICHMENT/20261101/12/2f93aff4-6cfd-340c-8694-386ddc0b9316/1_org_zoom.jpg"
      ],
      "is_fast_delivery": false,
      "is_free_shipping": false,
      "is_in_stock": true,
      "is_official_seller": true,
      "original_price": 130899,
      "platform": "trendyol",
      "price": 130899,
      "rank": 1,
      "rating_score": 4.55,
      "review_count": 103,
      "shop_id": "968",
      "spu_id": "920977566",
      "title": "iPhone 18 Pro 256GB Burgundy",
      "total_count": 189,
      "url": "https://www.trendyol.com/apple/iphone-18-pro-256gb-burgundy-p-1198082308?boutiqueId=691662&merchantId=968",
      "variant_label": "Tek Ebat"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier. |
| `results[].title` | Title or display name of the product. |
| `results[].price` | Current listing price in Turkish lira. |
| `results[].original_price` | Original listing price before discounts in Turkish lira. |
| `results[].rating_score` | Average user rating score out of 5. |
| `results[].review_count` | Total count of reviews submitted for the product. |
| `results[].is_in_stock` | Boolean indicator showing if the item is currently in stock. |
| `results[].is_official_seller` | Boolean indicator showing whether the merchant is verified as an official brand seller. |
| `results[].total_count` | Total count of matching products, where 100000 represents 100,000 or more. |
| `next_page_token` | Token passed to retrieve the subsequent page of listings. |

### Notes

- Provide category_id, brand_id, or both to define the search target.
- Each request returns up to 36 products per page.
- Pass next_page_token into page_token on the following call to retrieve the next page.
- A total_count value of 100000 indicates 100,000 or more matching products.

### Pricing

$0.015166 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/category-products.json`](../../../catalog/models/trendyol/category-products.json) · Store page: https://www.sandbase.ai/model/trendyol/category-products
