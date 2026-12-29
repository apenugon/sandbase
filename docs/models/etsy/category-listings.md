# Etsy Category Listings API: pricing, parameters and code examples

`etsy/category-listings` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/etsy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=etsy%2Fcategory-listings#inspect)

**Price:** variable (reference: $0.00107) · **Modes:** sync

List product listings from a specified Etsy category path. Returns item titles, URLs, current and original pricing, shop identifiers, images, and advertising status.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00107**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Fcategory-listings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Fcategory-listings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/category-listings", "category": "jewelry/necklaces"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/category-listings', {'category': 'jewelry/necklaces'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("etsy/category-listings", {
  "category": "jewelry/necklaces"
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
	result, err := c.Run(ctx, "etsy/category-listings", sandbase.Params{
		"category": "jewelry/necklaces",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/etsy/category-listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page of the category, from 1 (Etsy serves at most 250). range 1–250 |
| `category` | string | yes | Etsy category path, as in https://www.etsy.com/c/<category>, e.g. jewelry/necklaces.  |

## Details

This endpoint retrieves product listings found within a specific Etsy category path. It requires the category slug and accepts an optional page number between 1 and 250. Returned data includes item details, shop information, image URLs, and ad indicators.

### Use cases

- Monitor discounted items and price changes across specific product categories.
- Track competitor shops and their listed items within an Etsy category.
- Aggregate category catalog data for market research and product demand analysis.
- Identify sponsored listings to analyze advertising activity within specific categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/category-listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "jewelry/necklaces"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | Etsy category path, as in https://www.etsy.com/c/<category>, e.g. jewelry/necklaces. |
| `page` | integer | No | Page of the category, from 1 (Etsy serves at most 250). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "currency": "USD",
        "image": "https://i.etsystatic.com/48147131/r/il/4e4f90/9067562765/il_fullxfull.9067562765_3imc.jpg",
        "isAd": true,
        "listingId": "4637462521",
        "originalPrice": 96,
        "price": 72,
        "shopId": "48147131",
        "shopName": "NavyGems",
        "title": "Resilience Necklace, Natural Moonstone Encouragement Gift for Friend, Strength & Courage Crystal Jewelry, New Year Reminder Stone Pendant",
        "url": "https://www.etsy.com/listing/4637462521/resilience-necklace-natural-moonstone"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the category query returned results. |
| `data.items[]` | List of items found on the requested category page. |
| `data.items[].listingId` | Unique numeric identifier for the Etsy listing. |
| `data.items[].title` | Title of the product listing. |
| `data.items[].price` | Current selling price of the item. |
| `data.items[].originalPrice` | Base price of the item prior to discounts. |
| `data.items[].currency` | Currency code associated with the listed prices. |
| `data.items[].isAd` | Indicates whether the listing is a paid advertisement. |
| `data.items[].shopName` | Name of the seller shop. |
| `data.items[].url` | Direct URL to the item page on Etsy. |

### Notes

- The category parameter accepts the path following 'https://www.etsy.com/c/', such as 'jewelry/necklaces'.
- Pagination is controlled via the page parameter, with supported values ranging from 1 to 250.
- The found attribute indicates whether items were successfully retrieved for the given category.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00107 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/category-listings.json`](../../../catalog/models/etsy/category-listings.json) · Store page: https://www.sandbase.ai/model/etsy/category-listings
