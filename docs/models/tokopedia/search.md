# Tokopedia Product Search API: pricing, parameters and code examples

`tokopedia/search` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fsearch#inspect)

**Price:** $0.013188 per run in this example (actual price may vary) · **Modes:** sync

Search for products on Tokopedia by keyword with price filters and sorting options.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.013188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/search", "keyword": "kopi bubuk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/search', {'keyword': 'kopi bubuk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/search", {
  "keyword": "kopi bubuk"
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
	result, err := c.Run(ctx, "tokopedia/search", sandbase.Params{
		"keyword": "kopi bubuk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest,…  |
| `keyword` | string | yes | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names.  |
| `max_price` | string |  | Highest price in rupiah, 0 or more.  |
| `min_price` | string |  | Lowest price in rupiah, 0 or more.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves Tokopedia product listings matching a specified search term, returning 20 items per page. Results include product identifiers, titles, current and original prices in IDR, store information, review scores, and sales estimates. Requests accept query keywords alongside optional price boundaries, sorting orders, and pagination tokens.

### Use cases

- Track competitor product prices and stock availability across Indonesian e-commerce stores.
- Monitor product search rankings and seller tier ratings for specific brand keywords.
- Analyze market sales volume indicators and customer ratings for niche consumer goods.
- Aggregate catalog metadata and product image links for catalog matching.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "kopi bubuk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names. |
| `max_price` | string | No | Highest price in rupiah, 0 or more. |
| `min_price` | string | No | Lowest price in rupiah, 0 or more. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order. search, category_products and shop_products: default, best_seller, most_reviewed, price_asc, price_desc, newest; in shop_products, default is the store's own order. reviews: helpful (default), newest, rating_desc, rating_asc. shop_reviews: newest (default), helpful, rating_desc, rating_asc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.VHm1ec-rTMJOqO4ir1640HdUsCNG9_UQXSN0u7mS0qJMj3RZgb0g82eJmBuuD7gHVELlUBzAldFOa3XfwJTnuoDuplq_EStkCEFT_yxendpGrDR2c2gZDUcFiGA22zECuUqx9SLzNchVG5fq30o3b4R9B...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "collected_at": "2026-12-27T08:45:40+00:00",
      "currency": "IDR",
      "id": "103573356349",
      "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/13ae523dfc9845c4853d32c7746c1c88~tplv-aphluv4xwc-white-pad-v1:200:200.jpeg?lk3s=972...",
      "is_in_stock": true,
      "location": "Jakarta Barat",
      "platform": "tokopedia",
      "price": 101700,
      "product_key": "one-two-cups-tempat-bubuk-kopi-filter-powder-cup-stainless-steel-okl01-1736479313705469884-1736479298284128188",
      "rank": 1,
      "rating_score": 5,
      "sales_count_label": "1 terjual",
      "shop_domain": "affselvstore",
      "shop_id": "14509681",
      "shop_name": "Affselv",
      "shop_tier": 2,
      "shop_url": "https://www.tokopedia.com/affselvstore",
      "title": "Tempat Bubuk Kopi Filter Powder Cup Stainless Steel - OKL01 One Two Cups",
      "total_count": 49430,
      "url": "https://www.tokopedia.com/affselvstore/one-two-cups-tempat-bubuk-kopi-filter-powder-cup-stainless-steel-okl01-1736479313705469884-1736479298284128188"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the product listing. |
| `results[].title` | Display title of the product listing. |
| `results[].price` | Current product price in Indonesian Rupiah (IDR). |
| `results[].original_price` | Original retail price before discounts, expressed in Indonesian Rupiah (IDR). |
| `results[].rating_score` | Average customer rating score out of 5. |
| `results[].sales_count_label` | Sales volume label displayed on the platform interface. |
| `results[].shop_name` | Name of the merchant store offering the item. |
| `results[].location` | Geographic location of the merchant store. |
| `results[].total_count` | Total count of matching items reported for the query. |
| `next_page_token` | Opaque token passed to fetch the next page of results. |

### Notes

- Results return 20 items per page; provide next_page_token as page_token on subsequent calls to fetch up to 100 pages.
- Price filter values min_price and max_price accept non-negative values in Indonesian Rupiah.
- Supported sort values include default, best_seller, most_reviewed, price_asc, price_desc, and newest.
- The final page of results omits the next_page_token field.

### Pricing

$0.013188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/search.json`](../../../catalog/models/tokopedia/search.json) · Store page: https://www.sandbase.ai/model/tokopedia/search
