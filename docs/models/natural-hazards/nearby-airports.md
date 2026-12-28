# Natural Hazards Nearby Airports API: pricing, parameters and code examples

`natural-hazards/nearby-airports` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fnearby-airports#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

List the closest airports to a specified geographic coordinate pair, ordered by distance.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fnearby-airports#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fnearby-airports#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/nearby-airports", "latitude": 31.23, "longitude": 121.47}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/nearby-airports', {'latitude': 31.23, 'longitude': 121.47})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/nearby-airports", {
  "latitude": 31.23,
  "longitude": 121.47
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
	result, err := c.Run(ctx, "natural-hazards/nearby-airports", sandbase.Params{
		"latitude": 31.23,
		"longitude": 121.47,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/nearby-airports` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `latitude` | number | yes | Latitude of the center point, -90 to 90; pass it with longitude.  |
| `longitude` | number | yes | Longitude of the center point, -180 to 180; pass it with latitude.  |
| `radius_km` | string |  | Distance from the point in kilometers, 1 to 500; 100 when left out.  |
| `airport_type` | string |  | large_airport, medium_airport, small_airport, heliport, seaplane_base, balloonport or closed.  |
| `scheduled_only` | string |  | true for airports with scheduled passenger flights only.  |

## Details

This endpoint returns up to 20 airports closest to a target location, sorted from nearest to farthest with distance in kilometers. It requires latitude and longitude coordinates, with optional filters for airport category, search radius, and scheduled passenger service. Results contain facility identifiers, coordinates, elevation, and municipality details.

### Use cases

- Identify nearby aviation facilities within a given radius of a natural hazard event.
- Filter for operational airports with scheduled commercial flights near an emergency response area.
- Map local helipads and airfields relative to ground monitoring sensor stations.
- Assess aviation infrastructure density around specific geographic coordinates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/nearby-airports" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"latitude": 31.23, "longitude": 121.47}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `latitude` | number | Yes | Latitude of the center point, -90 to 90; pass it with longitude. |
| `longitude` | number | Yes | Longitude of the center point, -180 to 180; pass it with latitude. |
| `airport_type` | string | No | large_airport, medium_airport, small_airport, heliport, seaplane_base, balloonport or closed. |
| `radius_km` | string | No | Distance from the point in kilometers, 1 to 500; 100 when left out. |
| `scheduled_only` | string | No | true for airports with scheduled passenger flights only. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "nearby_airports",
  "count": 13,
  "platform": "natural_hazards",
  "results": [
    {
      "airport_id": "329665",
      "airport_type": "heliport",
      "attribution": "Airport reference data from OurAirports (https://ourairports.com/data/) in the Public Domain.",
      "collected_at": "2026-12-27T14:53:52+00:00",
      "continent": "AS",
      "country_code": "CN",
      "distance_km": 2.86,
      "elevation_ft": 607,
      "has_scheduled_service": false,
      "icao": "CN-0078",
      "ident": "CN-0078",
      "latitude": 31.234386,
      "license": "Public-Domain",
      "longitude": 121.499617,
      "municipality": "Shanghai",
      "name": "Aurora Plaza Helipad",
      "platform": "natural_hazards",
      "rank": 1,
      "region_code": "CN-33",
      "source": "ourairports",
      "total_count": 13
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of airport records returned in the response. |
| `results[].airport_id` | Unique numerical identifier assigned to the airport facility. |
| `results[].airport_type` | Classification of the facility, such as heliport, small_airport, medium_airport, large_airport, or closed. |
| `results[].name` | Official or common name of the airport or landing site. |
| `results[].distance_km` | Distance in kilometers between the airport and the query coordinates. |
| `results[].has_scheduled_service` | True if the airport hosts scheduled passenger flights, otherwise false. |
| `results[].latitude` | Latitude coordinate of the airport in decimal degrees. |
| `results[].longitude` | Longitude coordinate of the airport in decimal degrees. |

### Notes

- Provide both latitude (-90 to 90) and longitude (-180 to 180) to establish the center search point.
- The search radius defaults to 100 kilometers when omitted and accepts values from 1 to 500 kilometers.
- Results are limited to at most 20 nearby airports, and no pagination parameters are supported.
- This data is provided for reference only and must not be used for navigation, flight planning, or evacuation routing.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/nearby-airports.json`](../../../catalog/models/natural-hazards/nearby-airports.json) · Store page: https://www.sandbase.ai/model/natural-hazards/nearby-airports
