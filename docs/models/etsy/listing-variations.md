# Etsy Listing Variations API: pricing, parameters and code examples

`etsy/listing-variations` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/etsy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=etsy%2Flisting-variations#inspect)

**Price:** about $0.01 per call · **Modes:** sync

A listing shows has_variation_pricing or you need the option values a buyer can pick.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Flisting-variations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Flisting-variations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/listing-variations", "listing_id": 1442569696}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/listing-variations', {'listing_id': 1442569696})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("etsy/listing-variations", {
  "listing_id": 1442569696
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
	result, err := c.Run(ctx, "etsy/listing-variations", sandbase.Params{
		"listing_id": 1442569696,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/etsy/listing-variations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency` | string |  | Currency.  |
| `listing_id` | number | yes | Listing id.  |

## Details

This API returns the selectable variation options, availability, and tier-specific pricing for an Etsy listing in the requested currency. It requires a numeric Etsy listing ID and accepts an optional currency code. If the specified listing does not configure multiple options, the API returns an empty property list.

### Use cases

- Retrieve all selectable product options such as size, color, or material for an item.
- Compare price differences between different tiers or finishes of a single listing.
- Verify whether an item uses flat pricing or varies by selected attribute.
- Sync real-time variation availability and attribute types into an inventory catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/listing-variations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 1442569696}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency. |
| `listing_id` | number | Yes | Listing id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "currency": "USD",
  "has_variation_pricing": false,
  "listing_id": 1442569696,
  "observed_at_ms": 1797239609333,
  "prices_exact": true,
  "properties": [],
  "property_count": 0,
  "url": "https://www.etsy.com/listing/1442569696/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `currency` | The three-letter currency code used for the variation prices. |
| `has_variation_pricing` | Indicates whether the price varies across different option selections. |
| `listing_id` | The unique numeric identifier of the Etsy listing. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the listing data was checked. |
| `prices_exact` | False if Etsy flagged variation pricing but output uniform base prices across options; otherwise true. |
| `properties` | List of variation attribute groups and their respective option values. |
| `property_count` | The total number of variation property groups configured on the listing. |
| `url` | The canonical web URL of the Etsy listing. |

### Notes

- Input listing identifiers can be retrieved using [etsy/listing](/apis/etsy/listing) or [etsy/similar-listings](/apis/etsy/similar-listings).
- An empty properties list and a property_count of 0 indicate the listing has no selectable buyer options.
- Variation prices reflect undiscounted list prices; listing-level sale discounts must be applied manually.
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing-variations.json`](../../../catalog/models/etsy/listing-variations.json) · Store page: https://www.sandbase.ai/model/etsy/listing-variations
