# Vrbo Property Details API: pricing, parameters and code examples

`vrbo/property` · data API · Vrbo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vrbo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vrbo%2Fproperty#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve comprehensive listing information for a specific Vrbo property, including room arrangements, amenities, host profiles, pricing, and guest reviews.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vrbo%2Fproperty#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vrbo%2Fproperty#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vrbo/property", "property_id": "19625233"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vrbo/property', {'property_id': '19625233'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vrbo/property", {
  "property_id": "19625233"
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
	result, err := c.Run(ctx, "vrbo/property", sandbase.Params{
		"property_id": "19625233",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vrbo/property` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `adults` | string |  | Parameter defines the number of adults, from 1 to 50. It defaults to 2.  |
| `locale` | string |  | Parameter defines the Vrbo site to use, as the locale in its URLs (e.g., en-gb for www.vrbo.com/en-gb). Each site has a single language and currency, which the results are in. It defaults to en-us. Available options:…  |
| `children` | string |  | Parameter defines the number of children, from 0 (default) to 20. Their ages must be set with children_ages.  |
| `property_id` | string | yes | Parameter defines the ID of the Vrbo property (e.g., 19625233). It's the property_id of the [Vrbo Search API](https://serpapi.com/vrbo-search-api) results, and the expediaPropertyId of Vrbo's property links (e.g.,…  |
| `check_in_date` | string |  | Parameter defines the check-in date of the stay to price. The format is **YYYY-MM-DD** (e.g., 2027-01-26). It must be used together with check_out_date. **When dates aren't set, Vrbo prices the property for dates it…  |
| `children_ages` | string |  | Parameter defines the age of each child, from 0 to 17. It's a comma-separated list of ages (e.g., 5 for one child, or 5,9 for two children). When children isn't set, it's the number of ages.  |
| `check_out_date` | string |  | Parameter defines the check-out date of the stay to price. The format is **YYYY-MM-DD** (e.g., 2027-01-29). It must be used together with check_in_date, and be later than it.  |

## Details

This API delivers structured property metadata directly from Vrbo listing pages using a unique property identifier. Users can inspect lodging descriptions, GPS coordinates, category ratings, nearby points of interest, and stay policies. It also calculates nightly and total rates when stay dates and guest counts are specified.

### Use cases

- Verify room setups and bed layouts before confirming vacation rental bookings.
- Monitor nightly and total lodging rates across specific date intervals.
- Display detailed amenity lists and house policies inside travel planning interfaces.
- Evaluate host ratings and guest reviews to measure property quality.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vrbo/property" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_id": "19625233"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `property_id` | string | Yes | Parameter defines the ID of the Vrbo property (e.g., 19625233). It's the property_id of the [Vrbo Search API](https://serpapi.com/vrbo-search-api) results, and the expediaPropertyId of Vrbo's property links (e.g., https://www.vrbo.com/274?expediaPropertyId=19625233). |
| `locale` | string | No | Parameter defines the Vrbo site to use, as the locale in its URLs (e.g., en-gb for www.vrbo.com/en-gb). Each site has a single language and currency, which the results are in. It defaults to en-us. Available options: en-us - United States - English (USD) (default) en-au - Australia - English (AUD) de-at - Austria - German (EUR) pt-br - Brazil - Portuguese (BRL) en-ca - Canada - English (CAD) fr-ca - Canada - French (CAD) da-dk - Denmark - Danish (DKK) fi-fi - Finland - Finnish (EUR) el-gr - Greece - Greek (EUR) it-it - Italy - Italian (EUR) ja-jp - Japan - Japanese (JPY) es-mx - Mexico - Spanish (MXN) nl-nl - Netherlands - Dutch (EUR) en-nz - New Zealand - English (NZD) no-no - Norway - Norwegian (NOK) pt-pt - Portugal - Portuguese (EUR) en-sg - Singapore - English (SGD) es-es - Spain - Spanish (EUR) sv-se - Sweden - Swedish (SEK) en-gb - United Kingdom - English (GBP) |
| `check_in_date` | string | No | Parameter defines the check-in date of the stay to price. The format is **YYYY-MM-DD** (e.g., 2027-01-26). It must be used together with check_out_date. **When dates aren't set, Vrbo prices the property for dates it suggests.** |
| `check_out_date` | string | No | Parameter defines the check-out date of the stay to price. The format is **YYYY-MM-DD** (e.g., 2027-01-29). It must be used together with check_in_date, and be later than it. |
| `adults` | string | No | Parameter defines the number of adults, from 1 to 50. It defaults to 2. |
| `children` | string | No | Parameter defines the number of children, from 0 (default) to 20. Their ages must be set with children_ages. |
| `children_ages` | string | No | Parameter defines the age of each child, from 0 to 17. It's a comma-separated list of ages (e.g., 5 for one child, or 5,9 for two children). When children isn't set, it's the number of ages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "property_result": {
    "address": "Destin, FL, USA",
    "amenities": [
      {
        "items": [
          "Wireless internet"
        ],
        "title": "Essentials"
      }
    ],
    "area_description": "Located in Destin, this vacation home is in the city center and on the beach. HarborWalk Village and Destin Commons are worth checking out if shopping is on ...",
    "category_ratings": [
      {
        "name": "Cleanliness",
        "rating": 9.4
      }
    ],
    "description": "At a Glance\n\n• Location: Southbay by the Gulf, Destin, Florida\n• Sleeps: Up to 8 guests\n• Bedrooms: 3\n• Bathrooms: 2.5\n• Size: 1,289 square feet\n• Beach acce...",
    "details": [
      "Sleeps 8"
    ],
    "extracted_price": 297,
    "extracted_price_per_night": 297,
    "extracted_total_price": 594,
    "gps_coordinates": {
      "latitude": 30.385535,
      "longitude": -86.478808
    },
    "highlights": [
      {
        "description": "Top-rated for its fully equipped kitchen, perfect for every meal.",
        "title": "Cook, dine, and unwind"
      }
    ],
    "host": {
      "details": [
        {
          "description": "Welcome to my personal vacation home in the heart of Destin!\n\nI’ve owned this special beach retreat for many years and take pride in keeping it clean, comfor..."
        }
      ],
      "image": "https://mediaim.expedia.com/lodgingprofile/19625233/8041c8d1-2857-479d-808d-3a3661877ab6.c1.jpg",
      "title": "Hosted by Patrick McCaghren"
    },
    "images": [
      {
        "original": "https://media.vrbo.com/lodging/20000000/19630000/19625300/19625233/v2/f2fcca66.jpg?impolicy=resizecrop&rw=1200&ra=fit",
        "thumbnail": "https://media.vrbo.com/lodging/20000000/19630000/19625300/19625233/v2/f2fcca66_b.jpg",
        "title": "Five acre lake on property (Stocked with bass and brim)."
      }
    ],
    "important_information": [
      {
        "details": [
          "Property # 274"
        ],
        "title": "You need to know"
      }
    ],
    "link": "https://www.vrbo.com/pdp/lo/19625233?adults=2",
    "nearby_places": [
      {
        "places": [
          {
            "distance": "0.8 km",
            "name": "Choctawhatchee Bay",
            "travel_time": "9 min walk"
          }
        ],
        "title": "What's nearby"
      }
    ],
    "policies": [
      {
        "details": [
          "Check in after 4:00 PM"
        ]
      }
    ],
    "popular_amenities": [
      "Pool"
    ],
    "price": "$297",
    "price_details": [
      "$594 for 2 nights"
    ],
    "price_per_night": "$297",
    "property_id": "19625233",
    "property_number": "274",
    "rating": 9.6,
    "rating_text": "Exceptional",
    "ratings": [
      {
        "count": 304,
        "description": "10 - Excellent",
        "percentage": 85,
        "rating": 10
      }
    ],
    "reviews": 359,
    "rooms_and_beds": [
      {
        "details": [
          "1 Queen Bed"
        ],
        "name": "Bedroom #2"
      }
    ],
    "spaces": [
      "Twin-size sofas in living room (new 2025)"
    ],
    "title": "Charming Coastal Retreat. 3-minute walk to Private Beach.",
    "total_price": "$594",
    "user_reviews": [
      {
        "author": "Colleen O.",
        "date": "Oct 22, 2026",
        "rating": 8.0,
        "rating_text": "Good",
        "text": "The location was great we were very happy with it. Our host Patrick was very easy to work with and very helpful in communicating. The unit was a bit dated th..."
      }
    ]
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:35:23 UTC",
    "id": "6b315a6b0c3a088870b73569",
    "json_endpoint": "https://serpapi.com/searches/8aOUGgjo0ewwIJ2gh8lT4ahzDLdLqjmbHNqJeUV-iwg/6b315a6b0c3a088870b73569.json",
    "markdown_endpoint": "https://serpapi.com/searches/8aOUGgjo0ewwIJ2gh8lT4ahzDLdLqjmbHNqJeUV-iwg/6b315a6b0c3a088870b73569.md",
    "processed_at": "2026-12-27 18:35:23 UTC",
    "raw_html_file": "https://serpapi.com/searches/8aOUGgjo0ewwIJ2gh8lT4ahzDLdLqjmbHNqJeUV-iwg/6b315a6b0c3a088870b73569.html",
    "status": "Success",
    "total_time_taken": 0.71,
    "vrbo_property_url": "https://www.vrbo.com/pdp/lo/19625233?adults=2"
  },
  "search_parameters": {
    "adults": 2,
    "engine": "vrbo_property",
    "locale": "en-us",
    "property_id": "19625233"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `property_result.title` | The main headline or title of the vacation rental listing. |
| `property_result.description` | The detailed textual overview of the property provided by the host. |
| `property_result.gps_coordinates.latitude` | The geographic latitude coordinate of the property location. |
| `property_result.extracted_total_price` | The numeric total cost for the stay including all fees for the requested dates. |
| `property_result.amenities[].items` | A list of individual amenities and features available within a specific category. |
| `property_result.rooms_and_beds[].name` | The designation for a specific room or sleeping area in the rental. |
| `property_result.rating` | The aggregate guest review score on a 10-point scale. |
| `property_result.images[].original` | The direct URL to the full-resolution property image. |
| `property_result.user_reviews[].text` | The written commentary provided by an individual guest review. |

### Notes

- The property_id parameter corresponds to the expediaPropertyId found in Vrbo URLs.
- Stay dates require the YYYY-MM-DD format and check_in_date must precede check_out_date.
- When stay dates are omitted, returned pricing reflects Vrbo's default suggested dates.
- Specifying children requires setting their ages as a comma-separated string via children_ages.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vrbo/property.json`](../../../catalog/models/vrbo/property.json) · Store page: https://www.sandbase.ai/model/vrbo/property
