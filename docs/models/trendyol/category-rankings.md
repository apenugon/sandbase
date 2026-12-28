# Trendyol Category Rankings API: pricing, parameters and code examples

`trendyol/category-rankings` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fcategory-rankings#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List the top 100 products in a Trendyol category ranked by sales, views, saves, or reviews.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fcategory-rankings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fcategory-rankings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/category-rankings", "category_id": "82"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/category-rankings', {'category_id': '82'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/category-rankings", {
  "category_id": "82"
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
	result, err := c.Run(ctx, "trendyol/category-rankings", sandbase.Params{
		"category_id": "82",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/category-rankings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gender` | string |  | women or men. It matters only in categories that have both, such as clothing and shoes; leave it out there and you get the women's list.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `category_id` | string | yes | A category number such as 164462: the id on categories rows, the value_id of a category row in search_facets, or web_category_id in product_detail. In category_products give this, brand_id or both.  |
| `ranking_type` | string |  | Which list: best_seller (default), top_viewed, most_favourite (most saved) or most_rated (most reviewed).  |

## Details

This endpoint returns the top 100 ranked products for a specified category, organized in pages of 20 items. It requires a category identifier and allows selection between best-selling, most viewed, most favorited, or most reviewed ranking criteria. An optional gender filter can narrow down results for dual-gender categories like clothing and shoes.

### Use cases

- Track leading products within target product categories over time.
- Identify trending items gaining position based on views and favorites.
- Analyze price points and discounts among the top-selling category items.
- Monitor customer review volumes and ratings for top-ranked competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/category-rankings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "82"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A category number such as 164462: the id on categories rows, the value_id of a category row in search_facets, or web_category_id in product_detail. In category_products give this, brand_id or both. |
| `gender` | string | No | women or men. It matters only in categories that have both, such as clothing and shoes; leave it out there and you get the women's list. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `ranking_type` | string | No | Which list: best_seller (default), top_viewed, most_favourite (most saved) or most_rated (most reviewed). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_rankings",
  "count": 20,
  "next_page_token": "pt1.CXZJBs0x22sWdk3q8G2-9toI3BOeKZhtcv9e7YzUtwTWACCj9RE-lt-Me0sTkkwFHUmIAogXTXtuclVaWPxM6t88DVKa1b_O_25O9ZFX9EPn2YEB-u_uHWW0yHwWHL2L2c9Wg09efx0JCCfBXZblY4Le5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "brand_id": "108614",
      "brand_name": "Bianco Lucci",
      "category_id": "82",
      "category_name": "Giyim",
      "collected_at": "2026-12-27T08:46:19+00:00",
      "currency": "TRY",
      "id": "1137687464",
      "image_url": "https://cdn.dsmcdn.com/ty2004/prod/QC_ENRICHMENT/20261103/17/07db95f7-aa34-3f84-87c7-8fa3515c2386/1_org_zoom.jpg",
      "image_urls": [
        "https://cdn.dsmcdn.com/ty2004/prod/QC_ENRICHMENT/20261103/17/07db95f7-aa34-3f84-87c7-8fa3515c2386/1_org_zoom.jpg"
      ],
      "is_fast_delivery": false,
      "is_free_shipping": true,
      "is_in_stock": true,
      "original_price": 678.82,
      "platform": "trendyol",
      "price": 665.24,
      "rank": 1,
      "ranking_type": "best_seller",
      "rating_score": 4.34,
      "review_count": 172,
      "shop_id": "107584",
      "title": "Kadın Siyah Bisiklet Yaka Dantel Kollu Oversize Pamuklu Bluz 1049 60286075",
      "total_count": 100,
      "url": "https://www.trendyol.com/bianco-lucci/kadin-siyah-bisiklet-yaka-dantel-kollu-oversize-pamuklu-bluz-1049-60286075-p-1137687464"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | The product's numerical position on the category ranking list. |
| `results[].id` | The unique product identifier. |
| `results[].title` | The full title of the product. |
| `results[].brand_name` | The name of the product's brand. |
| `results[].price` | The current selling price of the item. |
| `results[].original_price` | The price prior to discount, present only when the item is discounted. |
| `results[].rating_score` | The average customer rating score for the item. |
| `results[].review_count` | The total number of customer reviews for the product. |
| `results[].badges[]` | Badges highlighting product status, such as popular or rank increase indicators. |
| `next_page_token` | The cursor string required to fetch the next page of results. |

### Notes

- Rankings are capped at 100 total products, delivered across 5 pages of 20 items each.
- Pass next_page_token into page_token to retrieve subsequent pages until no token is returned.
- In categories separated by gender such as apparel, omitting the gender parameter returns the women's list by default.
- The original_price field is omitted from product objects that do not have an active discount.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/category-rankings.json`](../../../catalog/models/trendyol/category-rankings.json) · Store page: https://www.sandbase.ai/model/trendyol/category-rankings
