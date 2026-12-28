# Expedia Hotel Profile Details API: pricing, parameters and code examples

`expedia/profile` · data API · Expedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/expedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=expedia%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive hotel information, star classifications, guest review scores, and physical location data from an Expedia or Hotels.com property URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "expedia/profile", "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('expedia/profile', {'url': 'https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("expedia/profile", {
  "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"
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
	result, err := c.Run(ctx, "expedia/profile", sandbase.Params{
		"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/expedia/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Accepts a single hotel page URL from Expedia or compatible Hotels.com links to fetch property profiles or reviews. It does not accept search result pages. Car rental queries must pass full search URLs via the keyword…  |

## Details

This endpoint extracts detailed property profiles from Expedia and compatible Hotels.com hotel pages. It accepts a specific hotel link and outputs structured data including guest ratings, street addresses, geographic coordinates, and review highlights. Search result URLs are not supported.

### Use cases

- Verify hotel star ratings and guest scores for hospitality research.
- Extract standardized property addresses and coordinates for mapping tools.
- Analyze category review ratings such as cleanliness and service quality.
- Collect spoken staff languages and guest feedback summaries for travel planning tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/expedia/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Accepts a single hotel page URL from Expedia or compatible Hotels.com links to fetch property profiles or reviews. It does not accept search result pages. Car rental queries must pass full search URLs via the keyword parameter instead. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "expedia",
  "results": {
    "address": {
      "city": "Tokyo",
      "country": "JPN",
      "postal_code": "163-1055",
      "region": "Tokyo-to",
      "street": "3-7-1-2 Nishi Shinjuku"
    },
    "category_ratings": [
      {
        "label": "Cleanliness",
        "percent": 98
      }
    ],
    "hotel_id": "969939",
    "hotel_name": "Park Hyatt Tokyo",
    "hotel_url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information",
    "languages": [
      "Chinese (Mandarin), Dutch, English, French, German, Hindi, Japanese, Korean, Portuguese, Russian, Spanish, Ukrainian"
    ],
    "latitude": 35.685197,
    "longitude": 139.69013,
    "platform": "expedia",
    "property_type": "Hotel",
    "provider": "expedia",
    "rating": 9.6,
    "rating_label": "Exceptional",
    "rating_scale": 10,
    "review_count": 944,
    "review_summary": [
      {
        "category": "What guests liked",
        "mentions": 8,
        "text": "Breakfast was a highlight with a huge selection of food items and exceptional service."
      }
    ],
    "star_rating": 5
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.hotel_id` | The unique identifier assigned to the hotel by Expedia. |
| `results.hotel_name` | The official name of the accommodation. |
| `results.address.street` | The street address of the property location. |
| `results.rating` | The overall guest review score on the property profile. |
| `results.star_rating` | The official star rating classification of the accommodation. |
| `results.category_ratings[].label` | The specific feature evaluated by guests, such as cleanliness or staff service. |
| `results.category_ratings[].percent` | The satisfaction score percentage for the corresponding evaluation category. |
| `results.review_summary[].text` | A summary excerpt highlighting recurring guest feedback themes. |

### Notes

- The url input accepts direct property profile links from Expedia or Hotels.com, not search results pages.
- Geographic coordinates are returned as decimal latitude and longitude numbers.
- Languages spoken at the property are provided within a string array.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/expedia/profile.json`](../../../catalog/models/expedia/profile.json) · Store page: https://www.sandbase.ai/model/expedia/profile
