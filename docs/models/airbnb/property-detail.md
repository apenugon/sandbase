# Airbnb Property Details API: pricing, parameters and code examples

`airbnb/property-detail` · data API · Airbnb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/airbnb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=airbnb%2Fproperty-detail#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up detailed listing information for an Airbnb property using its room URL or listing ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Fproperty-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Fproperty-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "airbnb/property-detail", "url": "https://www.airbnb.com/rooms/12937"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('airbnb/property-detail', {'url': 'https://www.airbnb.com/rooms/12937'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("airbnb/property-detail", {
  "url": "https://www.airbnb.com/rooms/12937"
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
	result, err := c.Run(ctx, "airbnb/property-detail", sandbase.Params{
		"url": "https://www.airbnb.com/rooms/12937",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/airbnb/property-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host…  |
| `city` | string |  | Specifies the free-text city name filter for property detail queries. Enter a city name, not a property ID or country code.  |
| `max_price` | string |  | Sets the maximum property price filter as a numeric value. It must be greater than or equal to min_price. Use this to filter search results, not to constrain single API request costs or overall lodging budgets.…  |
| `min_price` | string |  | Sets the minimum property price filter as a numeric value when paired with max_price. This parameter filters listing search results and does not set an API usage cap. Filtering uses whole numbers: decimals round down…  |

## Details

Retrieve detailed metadata for an Airbnb listing, including host identity, guest capacity, amenities, review scores, and geographic coordinates. Provide a property URL or room ID to query the listing. Optional filters allow narrowing searches by city and price boundaries.

### Use cases

- Evaluate guest capacity, bed counts, and amenities across regional short-term rental listings.
- Track host credentials and superhost status for competitive hospitality benchmarking.
- Extract geographical coordinates and location strings to map rental clusters.
- Collect review scores and review volume to analyze guest satisfaction trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/airbnb/property-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.airbnb.com/rooms/12937"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host identifiers are not interchangeable. |
| `city` | string | No | Specifies the free-text city name filter for property detail queries. Enter a city name, not a property ID or country code. |
| `max_price` | string | No | Sets the maximum property price filter as a numeric value. It must be greater than or equal to min_price. Use this to filter search results, not to constrain single API request costs or overall lodging budgets. Filtering uses whole numbers: decimals round up (145.98 becomes 146). |
| `min_price` | string | No | Sets the minimum property price filter as a numeric value when paired with max_price. This parameter filters listing search results and does not set an API usage cap. Filtering uses whole numbers: decimals round down (39.81 becomes 39). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "property_detail",
  "platform": "airbnb",
  "results": {
    "amenities": [
      "Garden view"
    ],
    "beds": 2,
    "host_name": "Orestes",
    "id": "12937",
    "is_superhost": true,
    "lat": 40.7469,
    "lng": -73.9463,
    "location": "Queens, New York, United States",
    "person_capacity": 2,
    "platform": "airbnb",
    "property_type": "townhouse",
    "rating": 4.92,
    "rating_scale": 5,
    "review_count": 514,
    "room_type": "private_room",
    "text": "Private room, dedicated bath in a single-family townhouse, where I live and work (architect/photographer ).\nTotally renovated Queen Anne Historic Townhouse o...",
    "title": "1 Stop to Midtown! Private Bedroom, Landmark House",
    "url": "https://www.airbnb.com/rooms/12937"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the property listing. |
| `results.title` | Headline title displayed on the property listing. |
| `results.property_type` | Categorical code representing the building style, such as townhouse or apartment. |
| `results.room_type` | Category indicating the privacy level of the accommodation, such as private_room. |
| `results.person_capacity` | Maximum number of guests permitted in the property. |
| `results.amenities[]` | Individual feature or service provided at the property. |
| `results.rating` | Average guest review score out of the rating scale. |
| `results.is_superhost` | Indicates whether the host holds superhost status. |

### Notes

- The url parameter accepts either a complete property URL or a numeric room ID.
- Property identifiers and host identifiers are distinct and cannot be interchanged.
- Attributes such as room_type and property_type return as lowercase codes.
- Price and currency fields may be omitted from the response.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/airbnb/property-detail.json`](../../../catalog/models/airbnb/property-detail.json) · Store page: https://www.sandbase.ai/model/airbnb/property-detail
