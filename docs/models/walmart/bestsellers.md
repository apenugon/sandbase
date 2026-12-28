# Walmart Category Bestsellers API: pricing, parameters and code examples

`walmart/bestsellers` · data API · Walmart · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/walmart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=walmart%2Fbestsellers#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List ranked bestseller products for a specific Walmart US category. Provide a category ID and an optional page token to navigate up to 25 pages of ranked items.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=walmart%2Fbestsellers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=walmart%2Fbestsellers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "walmart/bestsellers", "category_id": "3944"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('walmart/bestsellers', {'category_id': '3944'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("walmart/bestsellers", {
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
	result, err := c.Run(ctx, "walmart/bestsellers", sandbase.Params{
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

Same call via the path form: `POST /v1/api/walmart/bestsellers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged. About 40 products per page and rank continues from the previous page, up to page 25; each page counts as…  |
| `category_id` | string | yes | A Walmart US category: an id from categories, such as 3944 or 3944_1060825.  |

## Details

This endpoint returns top-selling products in Walmart US categories, including sales ranks, pricing, inventory flags, and review metrics. It requires a category ID and accepts a pagination token for consecutive pages. Products maintain continuous rank values across up to 25 result pages.

### Use cases

- Track category ranking shifts for competing items across Walmart departments.
- Monitor product pricing and stock availability among top-selling merchandise.
- Extract review counts and average ratings for high-volume consumer goods.
- Identify dominant third-party merchants and direct retail listings within a specific category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/walmart/bestsellers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "3944"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A Walmart US category: an id from categories, such as 3944 or 3944_1060825. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged. About 40 products per page and rank continues from the previous page, up to page 25; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bestsellers",
  "count": 40,
  "next_page_token": "pt1.v1K_t5o0NMc-ZXsMCf9fUGpmIMOFNgnp3969-llMu2TI7AkR44PDwZzKjdxIrTPiTqhTlRdOH_R53vFqqJYqmV4ClEU4vHnI3wi9KNzwgVv9IbkXxttMLTFNebtiJGalCse4l7TdwLqgNkfM3879RSpY4...",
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
      "collected_at": "2026-12-27T14:59:32+00:00",
      "currency": "USD",
      "image_url": "https://i5.walmartimages.com/seo/TurboTax-Standard-2026-Federal-State-Tax-Return-Windows-11-Mac-15-Digital-Download_3269a914-8f9c-4e43-9b1d-b7ceb49c0c79.a858...",
      "image_urls": [
        "https://i5.walmartimages.com/seo/TurboTax-Standard-2026-Federal-State-Tax-Return-Windows-11-Mac-15-Digital-Download_3269a914-8f9c-4e43-9b1d-b7ceb49c0c79.a858..."
      ],
      "in_stock": true,
      "is_sponsored": false,
      "item_id": "21378620541",
      "name": "TurboTax Standard 2026 Federal & State Tax Return, Windows 11 & Mac 15 (Digital Download)",
      "platform": "walmart",
      "price": 79.99,
      "rank": 1,
      "rating": 2.3,
      "rating_scale": 5,
      "review_count": 3,
      "seller_name": "Walmart.com",
      "url": "https://www.walmart.com/ip/21378620541"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string passed to the next request to fetch the subsequent page of items. |
| `pagination.has_more` | Boolean indicator that specifies if additional result pages are available. |
| `results[].item_id` | Unique product identifier assigned by Walmart. |
| `results[].name` | Full title of the product listing. |
| `results[].price` | Current item price based on the default delivery address. |
| `results[].rank` | Numeric sales position of the item within the requested category. |
| `results[].rating` | Average user rating score on a scale defined by rating_scale. |
| `results[].seller_name` | Name of the merchant or storefront selling the product. |

### Notes

- Supply category identifiers in standard Walmart formats, such as 3944 or subcategory format 3944_1060825.
- Omit page_token on the first call, then pass the exact next_page_token from the previous response for subsequent pages.
- Results return approximately 40 products per page and span up to 25 pages with continuous rank numbers.
- Prices reflect the store default delivery destination in the United States.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/walmart/bestsellers.json`](../../../catalog/models/walmart/bestsellers.json) · Store page: https://www.sandbase.ai/model/walmart/bestsellers
