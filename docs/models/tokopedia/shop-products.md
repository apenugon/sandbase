# Tokopedia Store Products API: pricing, parameters and code examples

`tokopedia/shop-products` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fshop-products#inspect)

**Price:** $0.013188 per run in this example (actual price may vary) · **Modes:** sync

List products on sale from a Tokopedia merchant store with pricing, ratings, and platform sales counts. Filter by keyword or shelf identifier and order by criteria such as newest or best seller.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.013188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/shop-products", "shop": "ky-fast-indonesia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/shop-products', {'shop': 'ky-fast-indonesia'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/shop-products", {
  "shop": "ky-fast-indonesia"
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
	result, err := c.Run(ctx, "tokopedia/shop-products", sandbase.Params{
		"shop": "ky-fast-indonesia",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/shop-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number.  |
| `sort` | string |  | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest,…  |
| `keyword` | string |  | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `showcase_id` | string |  | Keep one shelf of the store: a numeric id from shop_showcases.  |

## Details

This endpoint retrieves product listings from a specified Tokopedia store. It requires a store identifier, URL, or store domain, with optional parameters for keywords, showcase shelves, and sort orders. Results return 20 items per page along with a pagination token.

### Use cases

- Monitor inventory and product assortment for specific Tokopedia merchants.
- Track price fluctuations across an entire store catalog.
- Extract item listings categorized under a specific store shelf or showcase.
- Analyze popular items using platform sales count labels and rating scores.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/shop-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "ky-fast-indonesia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number. |
| `keyword` | string | No | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `showcase_id` | string | No | Keep one shelf of the store: a numeric id from shop_showcases. |
| `sort` | string | No | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest, rating_desc, rating_asc. shop_reviews: newest (default), helpful, rating_desc, rating_asc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_products",
  "count": 20,
  "next_page_token": "pt1.OgWT_KFCTS_ZeQU0aGF2dZo3E8c-o2JH76_xctW3ELcMMGtqZK1E2vYrR7gtTcQ1uiLW9p60RJ-pjks7oXMQfXT2ViBEU6lNu-aSNtNDXthRZHjV2f8Swk5_HFNXO2_2z8z_us1R8TXzeBYbFIybp0X66...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "badges": [
        "Bisa COD"
      ],
      "collected_at": "2026-12-27T08:45:44+00:00",
      "currency": "IDR",
      "id": "103221790754",
      "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/036750ad5a074524b6658dd28b67c55c~tplv-aphluv4xwc-origin-jpeg.jpeg?lk3s=7a10017b&x-e...",
      "is_in_stock": true,
      "location": "Kab. Tangerang",
      "platform": "tokopedia",
      "price": 119000,
      "product_key": "ky-x19-earphone-tidur-g89-kacamata-headset-nirkabel-suara-stereo-level-hifi-kacamata-hitam-cerdas-ai-headphone-hubungkan-kacamata-untuk-iphone-dan-android-17...",
      "rank": 1,
      "rating_score": 5,
      "sales_count_label": "100+ terjual",
      "shop_domain": "ky-fast-indonesia",
      "shop_id": "7496156860489960224",
      "shop_name": "KY FAST INDONESIA",
      "shop_url": "https://www.tokopedia.com/ky-fast-indonesia",
      "title": "[Steven Stenly Exclusive]  G89 Kacamata Headset Nirkabel + X19 Earphone Ringan Terbaru, Suara Stereo Level HiFi, Kacamata Hitam Cerdas AI Headphone Hubungkan...",
      "total_count": 47,
      "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x19-earphone-tidur-g89-kacamata-headset-nirkabel-suara-stereo-level-hifi-kacamata-hitam-cerdas-ai-headphone-hu..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier. |
| `results[].title` | Title of the product listing. |
| `results[].price` | Current listing price in Indonesian Rupiah (IDR). |
| `results[].rating_score` | Average user rating score for the item. |
| `results[].sales_count_label` | Sales volume display text shown on Tokopedia, such as 100+ terjual. |
| `results[].shop_domain` | Store domain slug assigned to the seller. |
| `results[].total_count` | Total count of items matching the query within the store. |
| `next_page_token` | Token to fetch the subsequent page of results. |

### Notes

- The shop parameter accepts a store domain slug, full store link, or numeric store ID.
- Pass next_page_token into page_token with all other parameters identical to fetch up to 100 pages.
- Sorting options include default, best_seller, most_reviewed, price_asc, price_desc, and newest.
- The keyword parameter searches item names within the designated store up to 100 characters.

### Pricing

$0.013188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/shop-products.json`](../../../catalog/models/tokopedia/shop-products.json) · Store page: https://www.sandbase.ai/model/tokopedia/shop-products
