# Amazon France Product API: pricing, parameters and code examples

`amazon-fr/product` · data API · Amazon France · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon-france.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon-fr%2Fproduct#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have an ASIN or an amazon.fr product URL and want the current offer, stock and delivery promise, optionally for a specific French postcode or delivery country.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon-fr%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon-fr%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-fr/product", "asin": "B0GFBS22KN"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-fr/product', {'asin': 'B0GFBS22KN'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon-fr/product", {
  "asin": "B0GFBS22KN"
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
	result, err := c.Run(ctx, "amazon-fr/product", sandbase.Params{
		"asin": "B0GFBS22KN",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon-fr/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.fr /dp/ASIN or /gp/product/ASIN URL. Supply this or `asin`.  |
| `asin` | string |  | Ten-character Amazon Standard Identification Number. Supply this or `url`. Pattern: ^[A-Za-z0-9]{10}$.  |
| `country` | string |  | ISO 3166-1 alpha-2 delivery country outside France, e.g. AT, DE, BE (glow COUNTRY). Mutually exclusive with `postcode`; for France use `postcode`. Pattern: ^[A-Za-z]{2}$.  |
| `postcode` | string |  | French postcode to deliver to (glow LOCATION_INPUT). Mutually exclusive with `country`. Pattern: ^[0-9]{5}$.  |

## Details

This API retrieves product details from an Amazon France (amazon.fr) product listing, including featured offer pricing, inventory status, delivery estimates, merchant details, ratings, and image galleries. Requests require either a 10-character ASIN or a product URL. You can optionally supply a French postcode or international country code to retrieve location-specific shipping promises and prices.

### Use cases

- Tracking price fluctuations and stock availability for products sold on Amazon.fr.
- Checking localized shipping rates and delivery cutoff dates for specific French postal codes.
- Auditing whether Amazon or a third-party merchant holds the featured Buy Box offer.
- Extracting product feature bullets, descriptions, and high-resolution image URLs for catalog enrichment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-fr/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B0GFBS22KN"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Ten-character Amazon Standard Identification Number. Supply this or `url`. Pattern: ^[A-Za-z0-9]{10}$. |
| `country` | string | No | ISO 3166-1 alpha-2 delivery country outside France, e.g. AT, DE, BE (glow COUNTRY). Mutually exclusive with `postcode`; for France use `postcode`. Pattern: ^[A-Za-z]{2}$. |
| `postcode` | string | No | French postcode to deliver to (glow LOCATION_INPUT). Mutually exclusive with `country`. Pattern: ^[0-9]{5}$. |
| `url` | string | No | HTTPS amazon.fr /dp/ASIN or /gp/product/ASIN URL. Supply this or `asin`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B0GFBS22KN",
  "availability_text": "En stock",
  "byline": "Visiter la boutique Trust",
  "country": "FR",
  "delivery": {
    "benefit_program": "paid_shipping",
    "condition": null,
    "cutoff": null,
    "date": "samedi 2 janvier",
    "free": false,
    "message": "Livraison à 3,99 € samedi 2 janvier . Détails",
    "price_amount": 3.99,
    "price_text": "à 3,99 €",
    "type": "Livraison"
  },
  "destination": {
    "city": null,
    "country_code": null,
    "label": "États-Unis",
    "location_type": null,
    "postcode": null,
    "state": null
  },
  "destination_verified": false,
  "fastest_delivery": null,
  "features": [
    "MULTITÂCHE ÉPATANT – Connectez et alternez entre trois appareils Bluetooth à la fois : ce clavier sans fil multi-appareils est taillé pour les pros du multit..."
  ],
  "in_stock": true,
  "list_price": {
    "amount": null,
    "currency": null,
    "display": null
  },
  "marketplace_id": "A13V1IB3VIYZZH",
  "merchant_id": "A1X6FK5RDHNB96",
  "observed_at_ms": 1798333385785,
  "photos": [
    "https://m.media-amazon.com/images/I/71VY7aEFpOL._AC_SL1500_.jpg"
  ],
  "price": {
    "amount": 16.66,
    "currency": "EUR",
    "display": "16,66 €"
  },
  "rating": {
    "count": 846,
    "text": "4,3 sur 5 étoiles",
    "value": 4.3
  },
  "sold_by": "Amazon",
  "title": "Trust Vira Clavier sans Fil Bluetooth AZERTY Français, Rechargeable, Noir",
  "url": "https://www.amazon.fr/dp/B0GFBS22KN"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `asin` | The 10-character Amazon Standard Identification Number identifying the product. |
| `price.amount` | The current featured offer price as a numeric value. |
| `price.currency` | ISO currency code for the price, typically EUR. |
| `in_stock` | Boolean indicating whether the item is available to order. |
| `delivery.date` | The estimated delivery date string shown to the buyer. |
| `delivery.price_amount` | Shipping fee for standard delivery as a numeric value. |
| `rating.value` | Average customer review rating on a scale from 1.0 to 5.0. |
| `rating.count` | Total count of customer ratings submitted for the product. |
| `sold_by` | The merchant or entity selling the product offer. |
| `photos[]` | Direct URLs to the product's gallery images. |

### Notes

- Requests must include either `asin` (10 alphanumeric characters) or `url` (a valid amazon.fr product URL).
- The `postcode` (5-digit French postal code) and `country` (2-letter ISO code for non-France destinations) parameters are mutually exclusive.
- To find product ASINs by keyword before calling this endpoint, use [amazon-fr/search](/apis/amazon-fr/search).
- Data comes from Amazon France and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-fr/product.json`](../../../catalog/models/amazon-fr/product.json) · Store page: https://www.sandbase.ai/model/amazon-fr/product
