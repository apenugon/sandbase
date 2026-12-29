# eBay Seller Listings API: pricing, parameters and code examples

`ebay/seller-listings` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Fseller-listings#inspect)

**Price:** variable (reference: $0.00213) · **Modes:** sync

List active items offered by an eBay seller using their username, returning item details, prices, conditions, and listing formats.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00213**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fseller-listings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fseller-listings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/seller-listings", "username": "musicmagpie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/seller-listings', {'username': 'musicmagpie'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/seller-listings", {
  "username": "musicmagpie"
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
	result, err := c.Run(ctx, "ebay/seller-listings", sandbase.Params{
		"username": "musicmagpie",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/seller-listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | 1-based page of the seller's listings, 60 a page. Each page is billed as one request. default `1`; range 1– |
| `username` | string | yes | eBay seller username, as in https://www.ebay.com/usr/<username>, e.g. musicmagpie. eBay Search and eBay Product return it as sellerName.  |

## Details

This endpoint retrieves the active inventory of an individual eBay seller using their public username. It outputs 60 listings per page with item identifiers, pricing, images, locations, and buying formats. It also indicates whether additional pages of results remain.

### Use cases

- Track a competitor's active inventory and pricing over time.
- Monitor stock additions and catalog changes from specific merchant storefronts.
- Extract listing conditions and locations for market research across selected sellers.
- Audit a merchant's listings across auction and fixed-price formats.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/seller-listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "musicmagpie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | eBay seller username, as in https://www.ebay.com/usr/<username>, e.g. musicmagpie. eBay Search and eBay Product return it as sellerName. |
| `page` | integer | No | 1-based page of the seller's listings, 60 a page. Each page is billed as one request. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "hasMore": true,
    "items": [
      {
        "condition": "Pre-Owned",
        "currency": "USD",
        "image": "https://i.ebayimg.com/images/g/PUgAAOSwINNmnHVS/s-l500.webp",
        "itemId": "292287535717",
        "listingType": "Buy It Now",
        "location": "United Kingdom",
        "price": 5.3,
        "shippingCost": "+$4.46 delivery",
        "title": "PlayStation 4 : FIFA 18 VideoGames Value Guaranteed from eBay’s biggest seller!",
        "url": "https://www.ebay.com/itm/292287535717"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the seller was located and listings were retrieved. |
| `data.hasMore` | Indicates whether additional pages of listings exist for the seller. |
| `data.items[].itemId` | Unique numeric identifier assigned to the item listing. |
| `data.items[].title` | Headline title of the item listing. |
| `data.items[].price` | Current numeric price of the item. |
| `data.items[].currency` | Three-letter currency code for the item price. |
| `data.items[].condition` | Item state reported by the seller, such as Pre-Owned or Brand New. |
| `data.items[].listingType` | Format of the listing, such as Buy It Now or Auction. |
| `data.items[].shippingCost` | Text description of the delivery fee. |
| `data.items[].url` | Direct web link to the item listing on eBay. |

### Notes

- The username parameter accepts the exact handle found in the seller's public profile URL.
- Pagination uses a 1-based page parameter that returns up to 60 items per page.
- Check the data.hasMore field to determine if subsequent pages of inventory are available.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00213 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/seller-listings.json`](../../../catalog/models/ebay/seller-listings.json) · Store page: https://www.sandbase.ai/model/ebay/seller-listings
