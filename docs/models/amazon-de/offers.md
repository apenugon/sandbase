# Amazon Germany Offers API: pricing, parameters and code examples

`amazon-de/offers` · data API · Amazon Germany · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon-germany.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon-de%2Foffers#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You need who sells and ships an ASIN and at what displayed price; the seller set depends on the delivery location amazon.de derives from the exit IP.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Foffers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Foffers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-de/offers", "asin": "B07CNDW1TW"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-de/offers', {'asin': 'B07CNDW1TW'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon-de/offers", {
  "asin": "B07CNDW1TW"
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
	result, err := c.Run(ctx, "amazon-de/offers", sandbase.Params{
		"asin": "B07CNDW1TW",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon-de/offers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asin` | string | yes | 10-character Amazon ASIN. Pattern: ^[A-Za-z0-9]{10}$.  |

## Details

This API retrieves the all-offers listing panel for an ASIN on amazon.de, covering both the featured buy-box offer and secondary marketplace sellers. It requires a single 10-character Amazon Standard Identification Number (ASIN). All offer prices, fulfillment options, and delivery estimates are evaluated for delivery to Berlin, Germany (postcode 10115).

### Use cases

- Identify which merchant currently holds the featured Buy Box position on an amazon.de product listing.
- Monitor competitor pricing and fulfillment methods across all listed third-party sellers for an ASIN.
- Extract localized German shipping timeframes and delivery terms for an item.
- Verify product conditions and pricing tiers across new and used seller inventory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-de/offers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B07CNDW1TW"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | Yes | 10-character Amazon ASIN. Pattern: ^[A-Za-z0-9]{10}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B07CNDW1TW",
  "delivery_location": {
    "city": "Berlin",
    "country": "DE",
    "postcode": "10115"
  },
  "featured_offer": {
    "condition": "Neu",
    "delivery_text": "GRATIS Lieferung Mittwoch, 13. Januar für qualifizierte Erstbestellung",
    "price": {
      "amount": 0.28,
      "currency": "EUR",
      "display": "0,28 €"
    },
    "seller": "Amazon",
    "ships_from": "Amazon"
  },
  "marketplace": "amazon.de",
  "message": "Derzeit gibt es keine anderen Verkäufer, die deinem Standort und/oder deiner Artikelspezifikation entsprechen. Versuche, die Filter oder deinen Standort zu a...",
  "observed_at_ms": 1798333101091,
  "other_offer_count": 0,
  "other_offers": [],
  "title": "Bosch Professional 1x Schleifpapier C420 Standard for Wood and Paint (Holz und Farbe, 230 x 280 mm, Körnung P80, Zubehör Schwingschleifer)",
  "url": "https://www.amazon.de/dp/B07CNDW1TW"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `asin` | The 10-character Amazon Standard Identification Number for the queried product. |
| `delivery_location.postcode` | The German postal code used to determine offer availability and shipping calculation. |
| `featured_offer.condition` | The item condition of the featured offer, such as Neu (New). |
| `featured_offer.delivery_text` | The localized delivery promise text displayed on the storefront for the featured offer. |
| `featured_offer.price.amount` | The numeric cost of the featured offer as a floating-point number. |
| `featured_offer.price.currency` | The three-letter ISO currency code for the offer price, such as EUR. |
| `featured_offer.seller` | The name of the merchant selling the product in the featured offer. |
| `featured_offer.ships_from` | The company or logistics provider responsible for shipping the featured offer. |
| `other_offer_count` | The total number of secondary seller offers available for the configured delivery location. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the offer data was retrieved. |

### Notes

- The `asin` parameter must be a valid 10-character alphanumeric string matching pattern `^[A-Za-z0-9]{10}$`.
- All prices and shipping promises are fixed to Berlin postcode 10115 and reflect regional delivery availability.
- When no secondary merchants service the delivery area, `other_offers` returns an empty array and `other_offer_count` returns 0.
- To retrieve core product details such as descriptions, ratings, and specifications, use [amazon-de/product](/apis/amazon-de/product).
- Data comes from Amazon Germany and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-de/offers.json`](../../../catalog/models/amazon-de/offers.json) · Store page: https://www.sandbase.ai/model/amazon-de/offers
