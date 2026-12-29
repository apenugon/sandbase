# Fiverr Gig Search Listings API: pricing, parameters and code examples

`fiverr/search` · data API · Fiverr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fiverr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fiverr%2Fsearch#inspect)

**Price:** variable (reference: $0.036) · **Modes:** sync

Retrieve Fiverr gig listings from search or category URLs. Returns gig details including titles, pricing, delivery durations, and seller profiles.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.036**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fiverr%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fiverr%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiverr/search", "url": "https://www.fiverr.com/search/gigs?query=logo%20design"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiverr/search', {'url': 'https://www.fiverr.com/search/gigs?query=logo%20design'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fiverr/search", {
  "url": "https://www.fiverr.com/search/gigs?query=logo%20design"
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
	result, err := c.Run(ctx, "fiverr/search", sandbase.Params{
		"url": "https://www.fiverr.com/search/gigs?query=logo%20design",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fiverr/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Fiverr search or category page URL to extract gigs from.  |
| `limit` | integer |  | Maximum number of results to return (1-20, default 20). You are billed per result returned, so a lower limit costs less. range 1–20 |

## Details

This endpoint retrieves gig listings from a designated Fiverr search query or category link. It returns listing identifiers, titles, base prices, delivery times, and seller reputation metrics. Provide a valid Fiverr search or category URL along with an optional item limit.

### Use cases

- Monitor competitor pricing and delivery timeframes across freelance service categories.
- Track top-rated freelancer profiles and service titles for specific skill keywords.
- Analyze average service costs within specific digital marketing or design niches.
- Aggregate marketplace service options to evaluate vendor availability by country.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiverr/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.fiverr.com/search/gigs?query=logo%20design", "limit": 3}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Fiverr search or category page URL to extract gigs from. |
| `limit` | integer | No | Maximum number of results to return (1-20, default 20). You are billed per result returned, so a lower limit costs less. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "categoryId": "3",
        "duration": 5,
        "gigId": "124132182",
        "gigUrl": "https://www.fiverr.com/sidrraaa/do-modern-minimalist-logo-design",
        "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/124132182/original/77dc10f8804a3fa923c86e5975895de462feda8c.jpg",
        "price": 30,
        "sellerCountry": "PK",
        "sellerDisplayName": "Sidra",
        "sellerLevel": "level_two_seller",
        "sellerName": "sidrraaa",
        "sellerRatingCount": 3206,
        "sellerRatingScore": 4.982456,
        "sellerUrl": "https://www.fiverr.com/sidrraaa",
        "title": "create professional minimalist business logo design for your brand"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.items[].gigId` | Unique numeric identifier for the gig listing. |
| `data.items[].gigUrl` | Web address linking directly to the gig page. |
| `data.items[].title` | Headline description of the offered service. |
| `data.items[].price` | Base price of the service. |
| `data.items[].duration` | Expected delivery duration in days. |
| `data.items[].sellerDisplayName` | Public display name of the freelance seller. |
| `data.items[].sellerLevel` | Tier classification of the seller on the platform. |
| `data.items[].sellerRatingScore` | Numerical review score for the seller on a five-point scale. |
| `data.items[].sellerCountry` | Two-letter country code representing the location of the seller. |
| `found` | Boolean value indicating whether results were found for the query. |

### Notes

- The url parameter requires a full Fiverr search or category link.
- The limit parameter accepts an integer between 1 and 20, with a default value of 20.
- The found attribute reflects whether matching gigs exist for the requested link.

### Pricing

Billed at the data source's reported cost for the call, at most $0.036 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiverr/search.json`](../../../catalog/models/fiverr/search.json) · Store page: https://www.sandbase.ai/model/fiverr/search
