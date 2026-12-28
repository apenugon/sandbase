# Trendyol Product Details API: pricing, parameters and code examples

`trendyol/product-detail` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fproduct-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up full Trendyol product specifications, pricing, seller information, and customer review metrics using a product link or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/product-detail", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/product-detail', {'url': 'https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/product-detail", {
  "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"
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
	result, err := c.Run(ctx, "trendyol/product-detail", sandbase.Params{
		"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |

## Details

This endpoint returns detailed listing data from Trendyol, including titles, prices, attributes, images, and category paths. It also delivers seller details such as merchant ratings, official company names, and alternate seller counts. Queries accept either a full item URL or a standalone numeric product ID.

### Use cases

- Monitor competitor pricing and promotional discounts across specific Trendyol listings.
- Collect technical specifications, brand data, and variant labels for catalog enrichment.
- Evaluate merchant reliability and competing seller counts on shared product pages.
- Track customer sentiment trends through average rating scores and review totals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "trendyol",
  "results": {
    "attributes": [
      {
        "name": "Garanti Süresi",
        "value": "2 Yıl"
      }
    ],
    "barcode": "8681438104229",
    "basket_count_label": "2,6B",
    "bookmark_count_label": "177,7B",
    "brand_id": "25496",
    "brand_name": "Kiwi",
    "category_id": "847",
    "category_ids": [
      "1071"
    ],
    "category_name": "Mikser & Mikser Seti",
    "category_names": [
      "Elektronik"
    ],
    "collected_at": "2026-12-27T08:46:02+00:00",
    "comment_count": 8215,
    "currency": "TRY",
    "id": "33126417",
    "image_url": "https://cdn.dsmcdn.com/ty1000424/product/media/images/prod/PIM/20260812/07/63de258f-9d64-4edb-974c-d9ed1aeab105/1_org_zoom.jpg",
    "image_urls": [
      "https://cdn.dsmcdn.com/ty1000424/product/media/images/prod/PIM/20260812/07/63de258f-9d64-4edb-974c-d9ed1aeab105/1_org_zoom.jpg"
    ],
    "is_free_shipping": true,
    "is_in_stock": true,
    "original_price": 679,
    "other_seller_count": 22,
    "platform": "trendyol",
    "price": 679,
    "product_code": "935",
    "promotions": [
      "350 TL ve Üzeri Kargo Bedava (Satıcı Karşılar)"
    ],
    "rating_score": 4.29,
    "review_count": 16920,
    "shop_id": "120843",
    "shop_location": "İstanbul, Türkiye",
    "shop_logo_url": "https://cdn.dsmcdn.com/seller-store/uploads/120843/b5a23e63-1565-4d31-9e85-24883925b937.jpeg",
    "shop_name": "ONUR MARKET",
    "shop_official_name": "ÖZEN INTERNATIONAL İÇ VE DIŞ TİCARET ANONİM ŞİRKETİ",
    "shop_rating_score": 9.3,
    "shop_url": "https://www.trendyol.com/sr?mid=120843",
    "spu_id": "28087553",
    "storefront_code": "TR",
    "title": "Kmx-3608 El Mikseri",
    "url": "https://www.trendyol.com/p-33126417",
    "variant_labels": [
      "DsmColor: BEYAZ"
    ],
    "web_brand_id": "108839",
    "web_category_id": "101510"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The headline title of the product listing. |
| `results.price` | The current selling price in the store currency. |
| `results.original_price` | The baseline or pre-discount price of the item. |
| `results.attributes[]` | List of key-value pairs detailing product specifications and warranty terms. |
| `results.image_urls[]` | Array of full-resolution product image links. |
| `results.rating_score` | The average customer rating score on a 5-point scale. |
| `results.review_count` | The total count of submitted customer reviews. |
| `results.shop_name` | The public marketplace name of the primary seller. |
| `results.other_seller_count` | The number of alternate merchants offering this item. |
| `results.is_in_stock` | Boolean flag indicating whether the item is available for order. |

### Notes

- Accepts either a full Trendyol product URL or just the numeric product ID.
- The storefront_code indicates the local market domain, commonly TR with currency in TRY.
- Counts for bookmarks and basket additions are delivered as abbreviated text labels.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/product-detail.json`](../../../catalog/models/trendyol/product-detail.json) · Store page: https://www.sandbase.ai/model/trendyol/product-detail
