# Nextdoor Local Business Search API: pricing, parameters and code examples

`nextdoor/search` · data API · Nextdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nextdoor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nextdoor%2Fsearch#inspect)

**Price:** variable (reference: $0.0648) · **Modes:** sync

Search local businesses on Nextdoor by city and category to retrieve contact details, physical addresses, and profile links.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0648**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nextdoor%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nextdoor%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nextdoor/search", "city": "austin--tx", "query": "plumber"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nextdoor/search', {'city': 'austin--tx', 'query': 'plumber'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nextdoor/search", {
  "city": "austin--tx",
  "query": "plumber"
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
	result, err := c.Run(ctx, "nextdoor/search", sandbase.Params{
		"city": "austin--tx",
		"query": "plumber",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nextdoor/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | Nextdoor city slug, lowercase, with the city and its state or region joined by two hyphens, e.g. "austin--tx" or "york--england".  |
| `limit` | integer |  | Maximum number of businesses to return (1-20, default 20). You are billed per result returned, so a lower limit costs less. range 1–20 |
| `query` | string | yes | Business category to look for in that city, e.g. "plumber", "bakery", "electrician".  |
| `market` | string |  | Nextdoor market the city belongs to: "us" (nextdoor.com), "gb" (nextdoor.co.uk), or "ca" (ca.nextdoor.com). Defaults to "us". one of: `us`, `gb`, `ca` |

## Details

This endpoint returns business profiles from Nextdoor for a designated city and category query. It accepts a double-hyphenated city slug, a category keyword, an optional market code, and an item limit. Results include trade classifications, phone numbers, email addresses, coordinates, and operating status.

### Use cases

- Collect contact details for home service providers in a specific city.
- Map local retail and trade density using latitude and longitude coordinates.
- Enrich internal merchant databases with public Nextdoor profile links.
- Analyze trade category coverage across designated regional markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nextdoor/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "austin--tx", "limit": 5, "query": "plumber"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | Nextdoor city slug, lowercase, with the city and its state or region joined by two hyphens, e.g. "austin--tx" or "york--england". |
| `query` | string | Yes | Business category to look for in that city, e.g. "plumber", "bakery", "electrician". |
| `limit` | integer | No | Maximum number of businesses to return (1-20, default 20). You are billed per result returned, so a lower limit costs less. |
| `market` | string | No | Nextdoor market the city belongs to: "us" (nextdoor.com), "gb" (nextdoor.co.uk), or "ca" (ca.nextdoor.com). Defaults to "us". |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "address": "3500 Oakmont Boulevard, STE 200, Austin, TX, 78731, US",
        "addressLine": "3500 Oakmont Boulevard",
        "addressUnit": "STE 200",
        "categories": [
          "Plumber"
        ],
        "city": "Austin",
        "country": "US",
        "email": "christina@megadraincorp.com",
        "faveCount": 0,
        "hideAddress": false,
        "id": "business_126071364",
        "latitude": 30.308817,
        "locationStatus": "OPEN",
        "longitude": -97.754762,
        "name": "Mega Drain Corporation",
        "postalCode": "78731",
        "slug": "mega-drain-corporation-austin-tx",
        "state": "TX",
        "url": "https://nextdoor.com/pages/mega-drain-corporation-austin-tx/"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the search returned matching business records. |
| `data.items[].id` | Unique identifier for the Nextdoor business listing. |
| `data.items[].name` | Public operating name of the business. |
| `data.items[].categories[]` | Trade or industry classification assigned to the business. |
| `data.items[].address` | Full street address including unit, city, state, and postal code. |
| `data.items[].email` | Contact email address listed for the business. |
| `data.items[].phone` | Contact phone number formatted with country calling code. |
| `data.items[].latitude` | Geographic latitude coordinate of the business location. |
| `data.items[].longitude` | Geographic longitude coordinate of the business location. |
| `data.items[].url` | Canonical web address of the Nextdoor business page. |

### Notes

- The city parameter requires a lowercase slug joining the city and region with two hyphens, such as "austin--tx" or "york--england".
- The limit parameter accepts an integer between 1 and 20, defaulting to 20.
- The market parameter defaults to "us", with "gb" and "ca" available for United Kingdom and Canadian listings.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0648 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nextdoor/search.json`](../../../catalog/models/nextdoor/search.json) · Store page: https://www.sandbase.ai/model/nextdoor/search
