# eBay Product Reviews API: pricing, parameters and code examples

`ebay/product-reviews` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Fproduct-reviews#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

List customer reviews, rating breakdowns, and aggregate scores for an eBay catalog item using its product identifier.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fproduct-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fproduct-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/product-reviews", "productId": "19040936896"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/product-reviews', {'productId': '19040936896'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/product-reviews", {
  "productId": "19040936896"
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
	result, err := c.Run(ctx, "ebay/product-reviews", sandbase.Params{
		"productId": "19040936896",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/product-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Pagination cursor: pass the previous response's nextCursor; omit for the first page.  |
| `productId` | string | yes | eBay catalog product id (ePID), the number in https://www.ebay.com/p/<productId>, e.g. 19040936896. eBay Product returns it for a listing tied to a catalog product.  |

## Details

This endpoint retrieves buyer feedback and star ratings for an eBay catalog product page. It requires an eBay catalog product ID (ePID) and accepts an optional pagination cursor. Each response delivers individual reviews, reviewer details, verified transaction flags, and overall rating distributions.

### Use cases

- Analyze customer sentiment and common feedback themes for catalog goods.
- Monitor product quality and defect complaints across new and pre-owned conditions.
- Display aggregate star distributions and average ratings on external comparison portals.
- Track seller reliability and fulfillment feedback associated with specific catalog items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/product-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"productId": "19040936896"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `productId` | string | Yes | eBay catalog product id (ePID), the number in https://www.ebay.com/p/<productId>, e.g. 19040936896. eBay Product returns it for a listing tied to a catalog product. |
| `cursor` | string | No | Pagination cursor: pass the previous response's nextCursor; omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "condition": "new",
        "createdUtc": 1796515200,
        "helpfulVotes": 0,
        "rating": 5,
        "reviewId": "10000000339154674",
        "reviewer": "dabadbird",
        "soldBy": "dynamodeals.718",
        "text": "While this is a 2025 model it just didn't seem like it was wrapped up like it was factory from Sony but it performs well and looks good the extra controller ...",
        "title": "While this is a 2025 model it just didn'...",
        "unhelpfulVotes": 0,
        "verifiedPurchase": true
      }
    ],
    "nextCursor": "cur_plMoqkKxw-BvugRUsf-VwA",
    "rating": 4.9,
    "ratingDistribution": {
      "1": 40,
      "2": 13,
      "3": 25,
      "4": 125,
      "5": 2855
    },
    "totalRatings": 3058,
    "totalReviews": 1927
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.items[].reviewId` | Unique alphanumeric identifier for the individual review. |
| `data.items[].rating` | Score assigned by the reviewer on a scale from 1 to 5 stars. |
| `data.items[].title` | Headline or summary text of the review. |
| `data.items[].text` | Full written body of the review. |
| `data.items[].condition` | Condition of the item evaluated by the reviewer, such as new or pre-owned. |
| `data.items[].verifiedPurchase` | Boolean flag indicating whether the review corresponds to a verified platform order. |
| `data.rating` | Average star rating for the catalog product. |
| `data.ratingDistribution` | Object mapping each star rating level from 1 to 5 to its total count. |
| `data.nextCursor` | Token used to fetch the subsequent page of review results. |

### Notes

- The productId parameter requires the numeric eBay catalog product identifier (ePID) found in the product URL.
- Reviews return 10 items per page, sorted with the newest entries first.
- Supply the nextCursor value into the cursor parameter to retrieve subsequent pages.
- The found field indicates whether the requested product identifier exists in the catalog.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/product-reviews.json`](../../../catalog/models/ebay/product-reviews.json) · Store page: https://www.sandbase.ai/model/ebay/product-reviews
