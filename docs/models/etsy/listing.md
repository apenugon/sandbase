# Etsy Listing API: pricing, parameters and code examples

`etsy/listing` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/etsy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=etsy%2Flisting#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have a listing id or an etsy.com/listing/{id}/ URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Flisting#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Flisting#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/listing", "url": "https://www.etsy.com/listing/1442569696/bride-to-be-iced-coffee-glass-beer-can"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/listing', {'url': 'https://www.etsy.com/listing/1442569696/bride-to-be-iced-coffee-glass-beer-can'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("etsy/listing", {
  "url": "https://www.etsy.com/listing/1442569696/bride-to-be-iced-coffee-glass-beer-can"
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
	result, err := c.Run(ctx, "etsy/listing", sandbase.Params{
		"url": "https://www.etsy.com/listing/1442569696/bride-to-be-iced-coffee-glass-beer-can",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/etsy/listing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | An etsy.com listing URL: https://www.etsy.com/listing/{id}/..., a regional /uk/listing/{id}/ form or a {shop}.etsy.com/listing/{id} storefront URL.  |
| `currency` | string |  | Currency the listing price is returned in (Etsy's x-detected-locale). price_usd is always returned as well.  |
| `listing_id` | number |  | Numeric Etsy listing id (the number after /listing/ in a listing URL).  |

## Details

The Etsy Listing API retrieves detailed product data for a single item using its listing ID or Etsy URL. Returned data includes core metadata such as title, description, category taxonomy, tags, materials, imagery, and shop profile details. It also provides stock availability and localized pricing alongside standard USD amounts.

### Use cases

- Verify product stock availability and active listing status before initiating an order.
- Import item metadata, tags, and image URLs into an external inventory catalog or product database.
- Track competitor price adjustments and discount events across target Etsy storefronts.
- Extract category taxonomy and material attributes to enrich search indexing or product tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/listing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.etsy.com/listing/1442569696/bride-to-be-iced-coffee-glass-beer-can"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency the listing price is returned in (Etsy's x-detected-locale). price_usd is always returned as well. |
| `listing_id` | number | No | Numeric Etsy listing id (the number after /listing/ in a listing URL). |
| `url` | string | No | An etsy.com listing URL: https://www.etsy.com/listing/{id}/..., a regional /uk/listing/{id}/ form or a {shop}.etsy.com/listing/{id} storefront URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": {
    "full_path_taxonomy_ids": [
      891
    ],
    "level": 3,
    "name": "Drinkware",
    "path": "home_and_living.kitchen_and_dining.drink_and_barware.drinkware",
    "taxonomy_id": 1862
  },
  "created_at": 1792724329,
  "currency": "USD",
  "description": "Perfect glass for iced coffees, iced teas, sodas or any beverage.  \n20 oz Beer Can Glass",
  "discount_percent": null,
  "favorites": 0,
  "has_variation_pricing": false,
  "image_count": 1,
  "images": [
    {
      "height": 3000,
      "image_id": 4798486416,
      "url": "https://i.etsystatic.com/38814377/r/il/4ec0bd/4798486416/il_fullxfull.4798486416_gd73.jpg",
      "width": 2250
    }
  ],
  "is_available": true,
  "is_bestseller": false,
  "is_customizable": false,
  "is_digital": false,
  "is_made_to_order": false,
  "is_on_vacation": false,
  "is_sold_out": false,
  "language": "en-US",
  "listing_id": 1442569696,
  "materials": [
    "Glass"
  ],
  "observed_at_ms": 1797239607432,
  "price": {
    "amount": "15.00",
    "amount_minor": 1500,
    "currency": "USD",
    "formatted": "$15.00"
  },
  "price_usd_minor": 1500,
  "quantity": 1,
  "sale_price": null,
  "sale_price_usd_minor": null,
  "ships_from_country": "US",
  "shop": {
    "avatar_url": "https://i.etsystatic.com/iusa/664aed/96706734/iusa_75x75.96706734_oe94.jpg?version=0",
    "section_id": null,
    "section_name": null,
    "shop_id": 38814377,
    "shop_name": "AMGDesignsNC",
    "user_id": 703590372
  },
  "shop_subdomain_url": "https://amgdesignsnc.etsy.com/listing/1442569696",
  "state": "active",
  "tags": [
    "Bride To Be"
  ],
  "title": "Bride To Be, Iced Coffee Glass, Beer Can Glass, Coffee Glass,",
  "updated_at": 1792724329,
  "url": "https://www.etsy.com/listing/1442569696/bride-to-be-iced-coffee-glass-beer-can",
  "views": null,
  "when_made": "2020,2023"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `listing_id` | The unique numeric identifier for the Etsy listing. |
| `state` | The current status of the listing, such as active or inactive. |
| `is_available` | A boolean indicating whether the item is currently available for purchase. |
| `price.amount` | The listing price formatted as a decimal string in the requested currency. |
| `price_usd_minor` | The standard listing price in US cents (minor currency units). |
| `quantity` | The number of units currently available in stock. |
| `category.taxonomy_id` | The unique numeric identifier of the Etsy category taxonomy node. |
| `images[].url` | Direct URL pointing to the full-size hosted image asset. |
| `tags[]` | Keywords and search tags assigned to the listing by the seller. |
| `shop.shop_id` | The unique numeric identifier for the seller's Etsy shop. |

### Notes

- Requests can accept either a numeric `listing_id` or a full Etsy `url` (including standard URLs, regional paths like `/uk/`, or shop subdomains).
- Supported `currency` values for localized price outputs are USD, GBP, EUR, and CAD; `price_usd_minor` is always returned regardless of the requested currency.
- To retrieve SKU-level pricing or option combinations for multi-attribute items, call [etsy/listing-variations](/apis/etsy/listing-variations).
- To identify alternative recommendations or competitive items based on an item, query [etsy/similar-listings](/apis/etsy/similar-listings).
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing.json`](../../../catalog/models/etsy/listing.json) · Store page: https://www.sandbase.ai/model/etsy/listing
