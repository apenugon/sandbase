# Alibaba.com Product Image Search API: pricing, parameters and code examples

`alibaba-com/image-search` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fimage-search#inspect)

**Price:** $0.003834 per run in this example (actual price may vary) · **Modes:** sync

Search for visually similar Alibaba.com products using an image link or an existing product URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003834 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003834)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fimage-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fimage-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Use either `image_url` (a public JPG or PNG up to 5 MB) or `url` (an Alibaba.com product link). Send exactly one.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/image-search", "image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/image-search', {'image_url': 'https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/image-search", {
  "image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"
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
	result, err := c.Run(ctx, "alibaba-com/image-search", sandbase.Params{
		"image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/image-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |
| `region` | string |  | Optional on image_search: match only one box of the picture, given as x1,x2,y1,y2 in pixels of the original image (left, right, top, bottom), such as 100,400,100,400. Without it the platform picks the main subject.  |
| `image_url` | string |  | Link to the picture to match on image_search (http or https, jpg or png, up to 5 MB). Give image_url or url, not both.  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |
| `category_id` | string |  | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |

## Details

This endpoint returns visually matching products listed on Alibaba.com, delivering 20 results per page. Provide either an image URL pointing to a JPG or PNG file or an existing product URL to find comparable listings. You can optionally restrict matching to a specific rectangular bounding box within the image.

### Use cases

- Find wholesale suppliers offering products identical or similar to a reference photo.
- Identify direct manufacturers for an existing Alibaba.com product listing.
- Locate competitive listings with lower minimum order quantities for a specific item.
- Isolate and search for a single component or item shown inside a larger product photograph.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/image-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image_url": "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
| `image_url` | string | No | Link to the picture to match on image_search (http or https, jpg or png, up to 5 MB). Give image_url or url, not both. |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |
| `region` | string | No | Optional on image_search: match only one box of the picture, given as x1,x2,y1,y2 in pixels of the original image (left, right, top, bottom), such as 100,400,100,400. Without it the platform picks the main subject. |
| `url` | string | No | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "image_search",
  "count": 20,
  "next_page_token": "pt1.Yzcz8NOPztqAtnWY3pU3TABoB1obUW9aijTdiJqboGJm854hf7J0ibvfZVBDlewYvBORtH5OH22bf1oaqwQmbhqkQBRvMcJl8JustkbMPp9prAquIAt7NgYmWfEUtuurm8aF1hstCMrqjQX_AJVdNMQVH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "certification_names": [],
      "collected_at": "2026-12-27T09:01:57+00:00",
      "company_id": "282993354",
      "currency": "USD",
      "id": "1601617846699",
      "image_urls": [
        "https://s.alicdn.com/@sc04/kf/H9783cf64e5af453f8bc3c3925cfb28f3I.jpg"
      ],
      "is_guaranteed": false,
      "is_sponsored": false,
      "min_order_quantity": 300,
      "min_order_quantity_label": "Min. order: 300 pieces",
      "platform": "alibaba_intl",
      "price": 2.65,
      "price_label": "$2.65-2.90",
      "price_max": 2.9,
      "price_min": 2.65,
      "price_tiers": [],
      "rank": 1,
      "sales_count": 2,
      "sales_count_label": "2 sold",
      "seller_id": "2217022117188",
      "shop_country_code": "CN",
      "shop_id": "shengdeproduct",
      "shop_inspection_company": "SGS",
      "shop_is_gold_supplier": true,
      "shop_is_verified": true,
      "shop_join_years": 4,
      "shop_name": "Fuqing Shengde Ruibo Technology Co., Ltd.",
      "shop_rating": 4.6,
      "shop_review_count": 11,
      "shop_url": "https://shengdeproduct.en.alibaba.com/",
      "title": "SHENGDE Wholesale High Quality Eco Friendly Foldable Kids Non Slip Double Sided Travel Fitness Workouts Trendy TPE Yoga Mat",
      "unit": "pieces",
      "url": "https://www.alibaba.com/product-detail/SHENGDE-Wholesale-High-Quality-Eco-Friendly_1601617846699.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier for the matched product listing. |
| `results[].title` | The full listing title of the matching product. |
| `results[].price` | The lowest available unit price for the item in USD. |
| `results[].min_order_quantity` | The minimum number of units required to place an order. |
| `results[].image_urls` | List of direct image links associated with the product listing. |
| `results[].shop_name` | The commercial name of the supplier company selling the product. |
| `results[].shop_rating` | The supplier store's overall feedback score out of 5. |
| `results[].shop_is_verified` | Boolean flag indicating whether the seller has completed platform verification. |
| `next_page_token` | Opaque cursor string passed to retrieve the next page of results. |

### Notes

- Supply either image_url (JPG or PNG up to 5 MB) or url, but not both in the same request.
- The optional region parameter accepts pixel coordinates as x1,x2,y1,y2 (left, right, top, bottom) to isolate an image sub-region.
- Each page yields up to 20 products, with total matches capped by the platform at 100 or 300.
- For pagination, pass the next_page_token value into page_token on the subsequent call while keeping other parameters unchanged.

### Pricing

$0.003834 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/image-search.json`](../../../catalog/models/alibaba-com/image-search.json) · Store page: https://www.sandbase.ai/model/alibaba-com/image-search
