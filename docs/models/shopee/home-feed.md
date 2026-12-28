# Shopee Home Feed Products API: pricing, parameters and code examples

`shopee/home-feed` · data API · Shopee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shopee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shopee%2Fhome-feed#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List products featured in the Daily Discover home page feed across supported Shopee country stores. Returns platform metrics including price, discount percentage, sales numbers, and ratings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fhome-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fhome-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopee/home-feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopee/home-feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shopee/home-feed", {});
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
	result, err := c.Run(ctx, "shopee/home-feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shopee/home-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Sets the region code and takes precedence over region and URL inference. For search, profile, shop and shop_info, defaults to id (Indonesia) when unspecified; shop_info reads it from the domain when you pass a shop…  |
| `page_token` | string |  | For reviews and home_feed: to get the next page, pass the next_page_token from the previous response unchanged, with the other parameters the same. The first page needs no page_token. In the id store, a product has at…  |

## Details

Retrieves the rotating catalog of products presented on the Shopee home page Daily Discover section for signed-out visitors. Accepts a regional country code and returns platform product metadata, shop information, and pagination tokens. Because the underlying feed is a fixed regional pool rather than a search query, results cannot be filtered by keyword or category.

### Use cases

- Track which products appear on regional Shopee front pages over time.
- Monitor discount percentages and prices for featured marketplace items.
- Gather shop names and product ratings from high-exposure homepage placements.
- Analyze common categories displayed to signed-out shoppers in different countries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopee/home-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Sets the region code and takes precedence over region and URL inference. For search, profile, shop and shop_info, defaults to id (Indonesia) when unspecified; shop_info reads it from the domain when you pass a shop link. Configured domain detection includes sg, my, th, ph, vn, br, tw, mx, co, and cl, though a recognized domain does not guarantee data for every region. shop_info, product_specs and reviews accept only tw, vn, sg, my, ph, th, id, br and mx, and shop_info and reviews reject any other value. product_detail, product_specs and reviews usually read the region from the product URL, and a product is only found in its own market. categories, search_suggest and home_feed accept tw, vn, sg, my, ph, th, id, br and mx and default to sg; trending_searches accepts the same except br, where Shopee shows no trending searches. For these four, uppercase codes are accepted and other values are rejected. |
| `page_token` | string | No | For reviews and home_feed: to get the next page, pass the next_page_token from the previous response unchanged, with the other parameters the same. The first page needs no page_token. In the id store, a product has at most 5 pages of reviews (about 100 of the newest), and page 5 has no next_page_token. If a page of reviews could not be read, the call returns 503; retry with the same parameters, including the same page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "home_feed",
  "count": 57,
  "next_page_token": "pt1.-BDtVVYfdhqxrHLWdsLQubKK5Mbqffq2NMv_t0df0D-pukyyVbXUbQLiroBz4hPhrW9iIjUjqBRi6h6eBNVd6zUn5y7Yh5t3FaIwMSuLTyEz-4nxDK1N_DPr60ARxgUaJAacZG_pMEReVGgc1w-oFi3S4...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "shopee",
  "results": [
    {
      "category_id": "100535",
      "collected_at": "2026-12-27T14:55:10+00:00",
      "country": "sg",
      "currency": "SGD",
      "discount_pct": 99,
      "image_url": "https://down-sg.img.susercontent.com/file/sg-11134201-825a1-mg2g0iihasjt72",
      "image_urls": [
        "https://down-sg.img.susercontent.com/file/sg-11134201-825a1-mg2g0iihasjt72"
      ],
      "in_stock": true,
      "is_official_shop": false,
      "item_id": 42775201182,
      "liked_count": 51,
      "name": "Q10 High-Quality Bluetooth Earphones Ultra-Long Battery Life Noise Cancelling Gaming Sports 2-in-1 Dual Earphones TWS",
      "original_price": 53.51,
      "platform": "shopee",
      "price": 0.01,
      "rating": 4.69,
      "rating_count": 160,
      "rating_scale": 5,
      "recent_sold_count": 436,
      "shop_id": 1003080872,
      "shop_location": "Mainland China",
      "shop_name": "jueyao.sg",
      "sold_count": 436,
      "url": "https://shopee.sg/product/1003080872/42775201182"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of product items returned in the current page. |
| `next_page_token` | Token to pass into the subsequent request to retrieve the next page of products. |
| `pagination.has_more` | Boolean flag indicating whether more items are available in the feed. |
| `results[].item_id` | Unique platform identifier for the product. |
| `results[].name` | Title or display name of the product. |
| `results[].price` | Current listing price in the local currency. |
| `results[].original_price` | Listing price before discounts, omitted if no discount is present. |
| `results[].discount_pct` | Percentage discount applied to the original price. |
| `results[].sold_count` | Total historical count of items sold. |
| `results[].shop_name` | Display name of the merchant selling the item. |

### Notes

- Supported country codes are tw, vn, sg, my, ph, th, id, br, and mx, defaulting to sg when omitted.
- Returns around 60 items per page; provide next_page_token as page_token in the next request until next_page_token is null.
- The feed draws from a rotating pool of items that shifts slowly, meaning the same product may appear across multiple pages.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopee/home-feed.json`](../../../catalog/models/shopee/home-feed.json) · Store page: https://www.sandbase.ai/model/shopee/home-feed
