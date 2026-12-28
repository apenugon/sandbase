# Walmart Category Products API: pricing, parameters and code examples

`walmart/category-products` · data API · Walmart · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/walmart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=walmart%2Fcategory-products#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List product listings from a Walmart US category by category identifier, with options to sort and paginate through results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=walmart%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=walmart%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "walmart/category-products", "category_id": "3944"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('walmart/category-products', {'category_id': '3944'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("walmart/category-products", {
  "category_id": "3944"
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
	result, err := c.Run(ctx, "walmart/category-products", sandbase.Params{
		"category_id": "3944",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/walmart/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order: relevance (default), price_asc, price_desc, popular, top_rated or newest. Other values are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same. About 40 products per page, up to page 25; each page counts as one call.  |
| `category_id` | string | yes | A Walmart US category: an id from categories, such as 3944 or 3944_1060825.  |

## Details

This endpoint returns product listings and category metadata for Walmart US store categories. You provide a category identifier and optional sorting criteria to retrieve items with names, ratings, inventory status, and seller information. Pagination tokens allow navigation across up to 25 pages of category listings.

### Use cases

- Track competitor product availability and pricing variations across specific retail departments.
- Monitor sponsored item placement within electronics and home appliance categories.
- Aggregate product review counts and average ratings for market research on retail brands.
- Build catalog feeds populated with structured item identifiers, titles, and image links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/walmart/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "3944"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A Walmart US category: an id from categories, such as 3944 or 3944_1060825. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same. About 40 products per page, up to page 25; each page counts as one call. |
| `sort` | string | No | Sort order: relevance (default), price_asc, price_desc, popular, top_rated or newest. Other values are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_products",
  "count": 49,
  "next_page_token": "pt1.NMSY-GsYJc92x7xOk88IyEzdlPSBo67pe6D-GWPff_jVgANi1ZDHGURtUv3u2O7pSrmiTUmWOTnaxxa8XqmP4lNAuRfOEQdRUocOIQz_yeEcrUAi1QwG_K_oDodJ_U9UUr0VuSAPmaxILmRz1urFAt8iY...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "walmart",
  "results": [
    {
      "category_id": "3944",
      "category_name": "Electronics",
      "category_page_count": 25,
      "category_total_count": 900010,
      "collected_at": "2026-12-27T14:59:31+00:00",
      "currency": "USD",
      "image_url": "https://i5.walmartimages.com/seo/Hisense-55-M7-Mini-LED-QLED-4K-UHD-Google-Smart-TV-55M7SG-2026-Model-Hi-QLED-MiniLED-Full-Array-Local-Dimming-Dolby-Vision-H...",
      "image_urls": [
        "https://i5.walmartimages.com/seo/Hisense-55-M7-Mini-LED-QLED-4K-UHD-Google-Smart-TV-55M7SG-2026-Model-Hi-QLED-MiniLED-Full-Array-Local-Dimming-Dolby-Vision-H..."
      ],
      "in_stock": true,
      "is_sponsored": true,
      "item_id": "19117160038",
      "name": "Hisense 55\" M7 Mini-LED QLED 4K UHD Smart Google TV (55M7SG, 2026 Model) - Hi - QLED, MiniLED, Full Array Local Dimming, Dolby Vision, HDR10+, Built-in Subwo...",
      "platform": "walmart",
      "price": 284,
      "rating": 4.4,
      "rating_scale": 5,
      "review_count": 3425,
      "seller_name": "Walmart.com",
      "url": "https://www.walmart.com/ip/19117160038"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token used to retrieve the subsequent page of category results. |
| `pagination.has_more` | Boolean indicating whether additional pages of products exist. |
| `results[].item_id` | Unique identifier assigned to the product by the platform. |
| `results[].name` | Full title of the listed product. |
| `results[].price` | Current numerical price of the item according to the default delivery address. |
| `results[].in_stock` | Boolean indicating if the product is currently available. |
| `results[].is_sponsored` | Flag showing whether the product listing is a promoted placement. |
| `results[].rating` | Average user rating score for the product. |
| `results[].seller_name` | Name of the merchant or entity fulfilling the product. |

### Notes

- Applies exclusively to the Walmart US store.
- Pagination supports up to 25 pages of about 40 products each using next_page_token.
- Accepted values for sort are relevance, price_asc, price_desc, popular, top_rated, and newest.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/walmart/category-products.json`](../../../catalog/models/walmart/category-products.json) · Store page: https://www.sandbase.ai/model/walmart/category-products
