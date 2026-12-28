# Trendyol Store Products API: pricing, parameters and code examples

`trendyol/shop-products` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-products#inspect)

**Price:** $0.015166 per run in this example (actual price may vary) · **Modes:** sync

List products sold by a specific Trendyol merchant, with options to filter by keyword and price range.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015166 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015166)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fshop-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fshop-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/shop-products", "shop": "968"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/shop-products', {'shop': '968'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/shop-products", {
  "shop": "968"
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
	result, err := c.Run(ctx, "trendyol/shop-products", sandbase.Params{
		"shop": "968",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/shop-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>.  |
| `sort` | string |  | Order: default, price_asc, price_desc, best_seller, most_rated or newest. category_products defaults to best_seller.  |
| `keyword` | string |  | Search words in Turkish or English, such as kahve makinesi, up to 100 characters. In shop_products it searches inside the store. In categories it searches category names.  |
| `max_price` | string |  | Highest price in Turkish lira, 0 or more.  |
| `min_price` | string |  | Lowest price in Turkish lira, 0 or more.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns products listed by a single Trendyol store, including prices in Turkish lira, customer review metrics, category details, and stock availability. Queries require a store identifier or store URL, with optional parameters for keywords, sorting, and price boundaries.

### Use cases

- Monitor catalog changes and inventory levels for specific merchant stores.
- Track price fluctuations and discount patterns across competitor seller storefronts.
- Extract merchant product catalogs to benchmark customer ratings and review volumes.
- Filter a store's offerings by keyword to evaluate specific product lines and variants.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/shop-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "968"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>. |
| `keyword` | string | No | Search words in Turkish or English, such as kahve makinesi, up to 100 characters. In shop_products it searches inside the store. In categories it searches category names. |
| `max_price` | string | No | Highest price in Turkish lira, 0 or more. |
| `min_price` | string | No | Lowest price in Turkish lira, 0 or more. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order: default, price_asc, price_desc, best_seller, most_rated or newest. category_products defaults to best_seller. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_products",
  "count": 36,
  "next_page_token": "pt1.nBl9bkMyzOLzl35Ivsb4ObEa7ZL0jlbY-6Ss64cpzZqXyt3F6X2FCrPaMOz51fXyqSizaoAX623VVzmcbH8_nqFrbzBDu9JKlfY20hnMAWbCWSjE4nrIcb1iUyIdrL7SWTNV1Ps-BBZfoq_LGLM_C8Mny...",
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
      "category_id": "1058",
      "category_name": "Kulak içi TWS Bluetooth Kulaklık",
      "collected_at": "2026-12-27T08:46:04+00:00",
      "currency": "TRY",
      "id": "1198452610",
      "image_url": "https://cdn.dsmcdn.com/mnresize/400/-/ty1000513/product/media/images/prod/PIM/20261202/05/b4b69f5e-d9f4-48a0-b6c1-19163eba4524/1_org_zoom.jpg",
      "image_urls": [
        "https://cdn.dsmcdn.com/mnresize/400/-/ty1000513/product/media/images/prod/PIM/20261202/05/b4b69f5e-d9f4-48a0-b6c1-19163eba4524/1_org_zoom.jpg"
      ],
      "is_fast_delivery": false,
      "is_free_shipping": false,
      "is_in_stock": true,
      "is_official_seller": true,
      "original_price": 8999,
      "platform": "trendyol",
      "price": 8999,
      "rank": 1,
      "rating_score": 4.54,
      "review_count": 267,
      "shop_id": "968",
      "spu_id": "921314787",
      "title": "AirPods 5",
      "total_count": 28691,
      "url": "https://www.trendyol.com/apple/airpods-5-p-1198452610?boutiqueId=691662&merchantId=968&filterOverPriceListings=false&sav=true",
      "variant_label": "Tek Ebat"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on Trendyol. |
| `results[].title` | Title or display name of the product. |
| `results[].price` | Current sale price in Turkish lira. |
| `results[].original_price` | Base or pre-discount price in Turkish lira. |
| `results[].rating_score` | Average customer rating score on a 5-point scale. |
| `results[].review_count` | Total count of customer reviews submitted for the item. |
| `results[].is_in_stock` | Flag indicating whether the product is currently in stock. |
| `results[].total_count` | Total number of products matching the query across the store. |
| `next_page_token` | Token used to fetch the subsequent page of listings. |

### Notes

- Each page yields up to 36 product records.
- The shop parameter accepts either a numeric shop ID or a Trendyol store URL containing -m-<number> or mid=<number>.
- For pagination, pass next_page_token back as the page_token parameter with all other query parameters unchanged.
- A total_count value of 100000 denotes 100,000 or more matching products.

### Pricing

$0.015166 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/shop-products.json`](../../../catalog/models/trendyol/shop-products.json) · Store page: https://www.sandbase.ai/model/trendyol/shop-products
