# Tokopedia Category Products API: pricing, parameters and code examples

`tokopedia/category-products` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fcategory-products#inspect)

**Price:** $0.007188 per run in this example (actual price may vary) · **Modes:** sync

List products in a Tokopedia category with options to filter by price, condition, store tier, and rating.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/category-products", "category_id": "565"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/category-products', {'category_id': '565'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/category-products", {
  "category_id": "565"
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
	result, err := c.Run(ctx, "tokopedia/category-products", sandbase.Params{
		"category_id": "565",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest,…  |
| `is_cod` | string |  | true keeps products that can be paid on delivery.  |
| `condition` | string |  | new or used.  |
| `max_price` | string |  | Highest price in rupiah, 0 or more.  |
| `min_price` | string |  | Lowest price in rupiah, 0 or more.  |
| `shop_tier` | string |  | Keep one kind of store: official or power_merchant.  |
| `min_rating` | integer |  | Lowest product rating, a whole number from 1 to 5.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `category_id` | string | yes | A category number such as 565: an id from categories, first or second level, or any number in category_ids on product_detail.  |
| `is_discount` | string |  | true keeps discounted products only.  |
| `latest_days` | integer |  | Keep products listed in the last 7, 14, 30 or 90 days.  |

## Details

This endpoint returns paginated product listings from a designated Tokopedia category identifier, returning 20 items per call. Users supply a category ID and can refine results using filters such as price limits, store tier, minimum rating, and listing recency. The output includes item details, current and original prices in IDR, sales counts, and store locations.

### Use cases

- Track competitor pricing and discount patterns across specific catalog categories.
- Monitor top-rated items and sales volume labels within a niche market.
- Filter product catalogs to focus exclusively on official stores or power merchants.
- Identify newly listed items added within the last 7 to 90 days in a given category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "565"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A category number such as 565: an id from categories, first or second level, or any number in category_ids on product_detail. |
| `condition` | string | No | new or used. |
| `is_cod` | string | No | true keeps products that can be paid on delivery. |
| `is_discount` | string | No | true keeps discounted products only. |
| `latest_days` | integer | No | Keep products listed in the last 7, 14, 30 or 90 days. |
| `max_price` | string | No | Highest price in rupiah, 0 or more. |
| `min_price` | string | No | Lowest price in rupiah, 0 or more. |
| `min_rating` | integer | No | Lowest product rating, a whole number from 1 to 5. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `shop_tier` | string | No | Keep one kind of store: official or power_merchant. |
| `sort` | string | No | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest, rating_desc, rating_asc. shop_reviews: newest (default), helpful, rating_desc, rating_asc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_products",
  "count": 20,
  "next_page_token": "pt1.CKF_wA5evHhHH1btUbOzPTV72suKkR73S2vFsUPH1XGayRRaM3s1yj2Hd3m1oteoEzAJNPVsGx-2XIK-uCQmRjUFufYqr_a2UowfMSvvknjrBaG3WXl6U3SnwbCpvEh1-vKWNrfThpJvJvCyaNirZOOk5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "category_id": "578",
      "category_name": "Audio, Kamera & Elektronik Lainnya",
      "collected_at": "2026-12-27T08:45:53+00:00",
      "currency": "IDR",
      "id": "103330145233",
      "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/192a32081dfb4fbfab1529fac7bafdc3~tplv-aphluv4xwc-white-pad-v1:200:200.jpeg?lk3s=972...",
      "is_in_stock": true,
      "location": "Kab. Tangerang",
      "platform": "tokopedia",
      "price": 105000,
      "product_key": "baseus-headset-type-c-encok-cz11-earphone-wired-with-microphone-mic-tipe-c-ori-handsfree-kabel-original-1731586660482713532-1735387200012584892",
      "rank": 1,
      "rating_score": 5,
      "sales_count_label": "30+ terjual",
      "shop_domain": "pampamolshop",
      "shop_id": "582410",
      "shop_name": "Pampam Shop",
      "shop_tier": 2,
      "shop_url": "https://www.tokopedia.com/pampamolshop",
      "title": "Baseus Headset TYPE C Encok CZ11 Earphone Wired With Microphone Mic Tipe C Ori Handsfree Kabel Original",
      "total_count": 42247,
      "url": "https://www.tokopedia.com/pampamolshop/baseus-headset-type-c-encok-cz11-earphone-wired-with-microphone-mic-tipe-c-ori-handsfree-kabel-original-17315866604827..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on Tokopedia. |
| `results[].title` | Title or display name of the listed product. |
| `results[].price` | Current item price in Indonesian Rupiah (IDR). |
| `results[].original_price` | Pre-discount item price in Indonesian Rupiah (IDR), if applicable. |
| `results[].sales_count_label` | Text label displaying approximate units sold as formatted by the platform. |
| `results[].rating_score` | Average product rating score from customer feedback. |
| `results[].shop_name` | Display name of the store listing the item. |
| `results[].location` | City or regency of the merchant. |
| `next_page_token` | Token to pass into page_token for retrieving the subsequent page of results. |
| `pagination.has_more` | Boolean flag indicating whether additional result pages remain. |

### Notes

- Input category_id as a string, which can be obtained from category endpoints or product details.
- To paginate, provide next_page_token into page_token on the next request without altering other parameters, up to 100 pages.
- All monetary amounts are represented in Indonesian Rupiah (IDR).
- Filter parameters such as is_cod and is_discount accept string values of 'true'.

### Pricing

$0.007188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/category-products.json`](../../../catalog/models/tokopedia/category-products.json) · Store page: https://www.sandbase.ai/model/tokopedia/category-products
