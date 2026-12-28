# Trendyol Product Search API: pricing, parameters and code examples

`trendyol/search` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fsearch#inspect)

**Price:** $0.015166 per run in this example (actual price may vary) · **Modes:** sync

Search products on Trendyol's Turkish store by keyword, price range, and sort preference.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015166 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015166)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/search", "keyword": "kahve makinesi"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/search', {'keyword': 'kahve makinesi'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/search", {
  "keyword": "kahve makinesi"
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
	result, err := c.Run(ctx, "trendyol/search", sandbase.Params{
		"keyword": "kahve makinesi",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: default, price_asc, price_desc, best_seller, most_rated or newest. category_products defaults to best_seller.  |
| `keyword` | string | yes | Search words in Turkish or English, such as kahve makinesi, up to 100 characters. In shop_products it searches inside the store. In categories it searches category names.  |
| `max_price` | string |  | Highest price in Turkish lira, 0 or more.  |
| `min_price` | string |  | Lowest price in Turkish lira, 0 or more.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves product listings from Trendyol's Turkish marketplace matching specific keywords. Each entry includes product identifiers, pricing in Turkish lira, ratings, stock status, and merchant IDs. Queries accept language in Turkish or English alongside optional price filters and sorting orders.

### Use cases

- Track competitor pricing and stock availability across specific product segments.
- Monitor brand positioning and customer review counts on the Trendyol marketplace.
- Extract product catalog information including category names, titles, and image URLs.
- Identify top-rated or best-selling products within specific price boundaries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "kahve makinesi"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words in Turkish or English, such as kahve makinesi, up to 100 characters. In shop_products it searches inside the store. In categories it searches category names. |
| `max_price` | string | No | Highest price in Turkish lira, 0 or more. |
| `min_price` | string | No | Lowest price in Turkish lira, 0 or more. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order: default, price_asc, price_desc, best_seller, most_rated or newest. category_products defaults to best_seller. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 36,
  "next_page_token": "pt1.qiNr2NFHfG5zogcBRFgbRc30SXSMQQo_I4kUYiYb474-F11hevGkvZXnSeQvftHaxWTRKEDWUMg9-HZ-UzWgbYVwf-HBI923b32aC9HzCVo1vVVJbHDh4PwZcA58nicdM9P5a5uly4CAcINxYPR-C8Lz5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "brand_id": "1698",
      "brand_name": "Arzum",
      "category_id": "3113",
      "category_name": "Türk Kahvesi Makinesi",
      "collected_at": "2026-12-27T08:45:59+00:00",
      "currency": "TRY",
      "id": "146157",
      "image_url": "https://cdn.dsmcdn.com/mnresize/400/-/ty1000399/product/media/images/prod/PIM/20260518/10/bfec3b9c-76e1-4cd0-80eb-eb68e0d87e20/1_org_zoom.jpg",
      "image_urls": [
        "https://cdn.dsmcdn.com/mnresize/400/-/ty1000399/product/media/images/prod/PIM/20260518/10/bfec3b9c-76e1-4cd0-80eb-eb68e0d87e20/1_org_zoom.jpg"
      ],
      "is_fast_delivery": false,
      "is_free_shipping": true,
      "is_in_stock": true,
      "is_official_seller": false,
      "original_price": 1644.9,
      "platform": "trendyol",
      "price": 1644.9,
      "rank": 1,
      "rating_score": 4.57,
      "review_count": 15216,
      "shop_id": "734145",
      "spu_id": "71577018",
      "title": "OK004 Okka Minio Türk Kahvesi Makinesi Taşma Önleyici Sistem, 4 Fincan Kapasiteli, Bakır",
      "total_count": 15707,
      "url": "https://www.trendyol.com/arzum/ok004-okka-minio-turk-kahvesi-makinesi-tasma-onleyici-sistem-4-fincan-kapasiteli-bakir-p-146157?boutiqueId=61&merchantId=734145",
      "variant_label": "Tek Ebat"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the product listing. |
| `results[].title` | Full title of the product listing. |
| `results[].price` | Current checkout price in Turkish lira (TRY). |
| `results[].original_price` | Original listed price in Turkish lira before discounts. |
| `results[].brand_name` | Brand name associated with the item. |
| `results[].category_name` | Product category classification on the platform. |
| `results[].rating_score` | Average user rating score for the item. |
| `results[].review_count` | Total count of reviews submitted for the product. |
| `results[].shop_id` | Unique merchant identifier of the seller. |
| `next_page_token` | Token used in the page_token parameter to retrieve the next set of results. |

### Notes

- Each page yields up to 36 product results.
- To paginate, provide the next_page_token from the previous response into the page_token field without changing other query parameters.
- The keyword parameter supports Turkish or English text up to 100 characters.
- Queries yielding no exact matches may provide results for similar or related items.

### Pricing

$0.015166 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/search.json`](../../../catalog/models/trendyol/search.json) · Store page: https://www.sandbase.ai/model/trendyol/search
