# Booking Property Details API: pricing, parameters and code examples

`booking/profile` · data API · Booking · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/booking.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=booking%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up profile information, facilities, guest ratings, and location data for a single accommodation using its property URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=booking%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=booking%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "booking/profile", "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('booking/profile', {'url': 'https://www.booking.com/hotel/jp/park-hyatt-tokyo.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("booking/profile", {
  "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"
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
	result, err := c.Run(ctx, "booking/profile", sandbase.Params{
		"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/booking/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full URL to a single property page, preferably using the /hotel/ path format. Used by profile to fetch details, reviews to retrieve property reviews, and prices to check room rates. Destination search…  |
| `lang` | string |  | Specifies the property page display language, defaulting to British English. Accepts engb or enus for British or US English, and zhcn or zhtw for Simplified or Traditional Chinese (do not pass generic en or zh). This…  |
| `check_in` | string |  | Specifies the check-in date in YYYY-MM-DD format. Search and profile actions require both check_in and check_out to pass stay dates. For prices, this acts as the start date when start_date is omitted. Does not make…  |
| `currency` | string |  | Specifies the currency for property price displays, defaulting to USD. Accepts listed lowercase codes for search and profile actions, and uppercase three-letter codes for prices. This parameter does not change…  |
| `check_out` | string |  | Specifies the check-out date in YYYY-MM-DD format, which must be after check_in and provided together with it. Setting check_out alone will not pass stay ranges to search or profile actions.  |

## Details

This endpoint returns property details from Booking.com, including star ratings, category review scores, amenities, coordinates, and photo links. It requires a direct property page URL, with optional fields to set stay dates, display currency, and language. Room rates appear only when valid check-in and check-out dates are provided.

### Use cases

- Extract hotel descriptions, check-in windows, and facility lists for travel planning tools.
- Retrieve category review scores and overall guest ratings to evaluate accommodation quality.
- Capture geographic coordinates and address details to display properties on interactive maps.
- Catalog high-resolution property image URLs and room feature metadata across hotel chains.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/booking/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full URL to a single property page, preferably using the /hotel/ path format. Used by profile to fetch details, reviews to retrieve property reviews, and prices to check room rates. Destination search URLs are not supported. |
| `check_in` | string | No | Specifies the check-in date in YYYY-MM-DD format. Search and profile actions require both check_in and check_out to pass stay dates. For prices, this acts as the start date when start_date is omitted. Does not make bookings. |
| `check_out` | string | No | Specifies the check-out date in YYYY-MM-DD format, which must be after check_in and provided together with it. Setting check_out alone will not pass stay ranges to search or profile actions. |
| `currency` | string | No | Specifies the currency for property price displays, defaulting to USD. Accepts listed lowercase codes for search and profile actions, and uppercase three-letter codes for prices. This parameter does not change EveryInfra API billing. |
| `lang` | string | No | Specifies the property page display language, defaulting to British English. Accepts engb or enus for British or US English, and zhcn or zhtw for Simplified or Traditional Chinese (do not pass generic en or zh). This parameter does not translate review text. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "booking",
  "results": {
    "address": "163-1055 Tokyo-to, Shinjuku-ku, Nishishinjuku 3-7-1-2, Japan",
    "breakfast": "Buffet",
    "category_ratings": [
      {
        "name": "Staff",
        "score": 9.5
      }
    ],
    "check_in_from": "15:00",
    "check_out_until": "12:00",
    "city": "Tokyo",
    "collected_at": "2026-12-27T14:47:49+00:00",
    "country": "jp",
    "country_name": "Japan",
    "facilities": [
      "Indoor swimming pool"
    ],
    "hotel_chain": "Park Hyatt",
    "hotel_currency": "JPY",
    "id": 179810,
    "image_url": "https://cf.bstatic.com/xdata/images/hotel/max1024x768/926388753.jpg?k=f282ae9975c363dd2f99809ec7b3455d030ecb2ce43170d58714e6f574bd7039&o=",
    "image_urls": [
      "https://cf.bstatic.com/xdata/images/hotel/max1024x768/926388753.jpg?k=f282ae9975c363dd2f99809ec7b3455d030ecb2ce43170d58714e6f574bd7039&o="
    ],
    "latitude": "35.684871080031755",
    "longitude": "139.69104677438736",
    "name": "Park Hyatt Tokyo",
    "platform": "booking",
    "popular_facilities": [
      "Indoor swimming pool"
    ],
    "postal_code": "163-1055",
    "rating": 9.4,
    "rating_label": "Superb",
    "rating_scale": 10,
    "review_count": 128,
    "stars": 5,
    "stars_type": "stars",
    "text": "Park Hyatt Tokyo welcomes you home, thoughtfully crafting each moment with intuitive care to ensure every stay feels personally tailored. Located in Shinjuku...",
    "type": "hotel",
    "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.en-gb.html"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Name of the accommodation. |
| `results.address` | Full physical address of the property. |
| `results.category_ratings[].name` | Evaluation category name, such as Cleanliness or Staff. |
| `results.category_ratings[].score` | Numerical score awarded to the individual review category. |
| `results.facilities[]` | Service or amenity available at the property. |
| `results.latitude` | Geographic latitude coordinate of the property location. |
| `results.longitude` | Geographic longitude coordinate of the property location. |
| `results.rating` | Overall guest review score on the property's rating scale. |
| `results.review_count` | Total number of guest reviews submitted for the listing. |
| `results.stars` | Official star rating assigned to the accommodation. |

### Notes

- Both check_in and check_out must be provided in YYYY-MM-DD format to view room pricing; providing only one date does not return rates.
- The url parameter requires a direct property link, preferably using the /hotel/ path format, and does not accept city or destination search links.
- Language selection expects region-specific codes such as engb, enus, zhcn, or zhtw rather than generic two-letter language identifiers.
- Attributes such as country_name, postal_code, check_in_from, check_out_until, and meal_plan may be missing on select listings.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/booking/profile.json`](../../../catalog/models/booking/profile.json) · Store page: https://www.sandbase.ai/model/booking/profile
