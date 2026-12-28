# Trendyol Similar Products API: pricing, parameters and code examples

`trendyol/related-products` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Frelated-products#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List similar products displayed on a Trendyol product page using a product URL or product ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Frelated-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Frelated-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/related-products", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/related-products', {'url': 'https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/related-products", {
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
	result, err := c.Run(ctx, "trendyol/related-products", sandbase.Params{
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

Same call via the path form: `POST /v1/api/trendyol/related-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the similar products shown on an individual Trendyol product page. It requires a product URL or numeric product ID, with an optional pagination token. Output records include listing identifiers, current and original prices in Turkish lira, ratings, bookmark counts, and seller attributes.

### Use cases

- Track competing alternative listings shown alongside specific items.
- Analyze competitor pricing and discount patterns across substitute goods.
- Gather bookmark counts and review numbers across related catalog items.
- Check availability indicators such as in-stock status, free shipping, and fast delivery on related products.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/related-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_products",
  "count": 20,
  "next_page_token": "pt1.MeWDBn1DmvRS9lA3KNHYa2udjHLKpoAm6CpmAOgX9A69n-3kzFnH9xjkuDmgTFO-8qXjAR5p2tko5xB0a1UR4pw50H_bcw5JybeRKmp9A5KgoT0O45VwRsawfJfdcaBfpkfKxi_MoNJZxu5MurPEDvi2E...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "bookmark_count": 21938,
      "brand_id": "8607",
      "brand_name": "Sinbo",
      "category_id": "847",
      "category_name": "Mikser & Mikser Seti",
      "collected_at": "2026-12-27T08:46:13+00:00",
      "currency": "TRY",
      "id": "46700390",
      "image_url": "https://cdn.dsmcdn.com/ty1000452/product/media/images/prod/PIM/20260928/07/a2d8a663-9321-4b83-838a-7a63bebd1ceb/1_org_zoom.jpg",
      "image_urls": [
        "https://cdn.dsmcdn.com/ty1000452/product/media/images/prod/PIM/20260928/07/a2d8a663-9321-4b83-838a-7a63bebd1ceb/1_org_zoom.jpg"
      ],
      "is_fast_delivery": true,
      "is_free_shipping": true,
      "is_in_stock": true,
      "is_official_seller": false,
      "original_price": 693.97,
      "platform": "trendyol",
      "price": 683,
      "rank": 1,
      "rating_score": 4.18,
      "review_count": 1165,
      "shop_id": "107493",
      "title": "SMX-2758 El Mikseri 250W Turbo 5 Hızlı Mikser",
      "total_count": 24,
      "url": "https://www.trendyol.com/sinbo/smx-2758-el-mikseri-250w-turbo-5-hizli-mikser-p-46700390"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on Trendyol. |
| `results[].title` | Product title as displayed on the page. |
| `results[].price` | Current selling price in Turkish lira. |
| `results[].original_price` | List price prior to discounts in Turkish lira. |
| `results[].bookmark_count` | Count of users who saved the product to their favorites. |
| `results[].rating_score` | Average user rating score on a 5-point scale. |
| `results[].review_count` | Total count of reviews left for the product. |
| `results[].is_in_stock` | Indicates whether the item is currently available for order. |
| `next_page_token` | Pagination string to provide as page_token to fetch the next set of items. |

### Notes

- The url parameter accepts either a standard product URL or just the numeric product identifier.
- Responses return 20 items per page out of approximately 24 total available similar products.
- To fetch subsequent items, supply the next_page_token string into the page_token parameter while keeping the url unchanged.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/related-products.json`](../../../catalog/models/trendyol/related-products.json) · Store page: https://www.sandbase.ai/model/trendyol/related-products
