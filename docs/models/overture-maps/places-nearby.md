# Overture Maps Places Nearby API: pricing, parameters and code examples

`overture-maps/places-nearby` · data API · Overture Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/overture-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=overture-maps%2Fplaces-nearby#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Find businesses or POIs near a coordinate (coffee shops near a hotel, hospitals near an address, everything on a block).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=overture-maps%2Fplaces-nearby#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=overture-maps%2Fplaces-nearby#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "overture-maps/places-nearby", "latitude": 40.7484, "longitude": -73.9857}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('overture-maps/places-nearby', {'latitude': 40.7484, 'longitude': -73.9857})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("overture-maps/places-nearby", {
  "latitude": 40.7484,
  "longitude": -73.9857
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
	result, err := c.Run(ctx, "overture-maps/places-nearby", sandbase.Params{
		"latitude": 40.7484,
		"longitude": -73.9857,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/overture-maps/places-nearby` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string |  | Case-insensitive substring of the place name or brand name.  |
| `limit` | number |  | Maximum places returned, nearest first. Default 25.  |
| `category` | string |  | Overture category code, or several separated by commas (any matches), matched against the basic category, the primary category, every level of its hierarchy and alternates (coffee_shop, restaurant, hotel, airport,…  |
| `latitude` | number | yes | Center latitude (WGS84).  |
| `radius_m` | number |  | Search radius in meters, 1 to 2000. Default 500.  |
| `longitude` | number | yes | Center longitude (WGS84).  |
| `open_only` | boolean |  | Drop places marked permanently or temporarily closed. Default false.  |
| `min_confidence` | number |  | Drop places whose confidence is below this (0 to 1). 0.7 keeps mostly verified places.  |

## Details

The Overture Maps Places Nearby API returns points of interest and businesses surrounding a given geographic coordinate, ordered nearest first. It requires a latitude and longitude in WGS84 format, with an optional search radius up to 2000 meters. Results can be filtered by category, name substring, open status, and minimum confidence score.

### Use cases

- Find coffee shops or restaurants within walking distance of a hotel.
- Locate the nearest emergency facilities or hospitals to a specific street coordinate.
- Catalog all active commercial establishments situated on a specific city block.
- Identify nearby branded retail branches using a coordinate resolved from an address.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/overture-maps/places-nearby" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"latitude": 40.7484, "limit": 5, "longitude": -73.9857}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Overture category code, or several separated by commas (any matches), matched against the basic category, the primary category, every level of its hierarchy and alternates (coffee_shop, restaurant, hotel, airport, hospital; top levels such as food_and_drink, lodging, shopping, health_care). Legacy top-level names such as accommodation map to the current code. Spaces and hyphens count as underscores; case-insensitive. |
| `latitude` | number | Yes | Center latitude (WGS84). |
| `limit` | number | No | Maximum places returned, nearest first. Default 25. |
| `longitude` | number | Yes | Center longitude (WGS84). |
| `min_confidence` | number | No | Drop places whose confidence is below this (0 to 1). 0.7 keeps mostly verified places. |
| `name` | string | No | Case-insensitive substring of the place name or brand name. |
| `open_only` | boolean | No | Drop places marked permanently or temporarily closed. Default false. |
| `radius_m` | number | No | Search radius in meters, 1 to 2000. Default 500. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "© OpenStreetMap contributors, © Overture Maps Foundation. Places data is CDLA-Permissive-2.0, Foursquare-sourced records Apache-2.0; each record lists its so...",
  "center": {
    "latitude": 40.7484,
    "longitude": -73.9857
  },
  "count": 5,
  "observed_at_ms": 1798333272239,
  "places": [
    {
      "addresses": [
        {
          "country": "US",
          "freeform": "350 5th Ave",
          "locality": "New York",
          "postcode": "10118-0001",
          "region": "US-NY"
        }
      ],
      "basic_category": null,
      "brand": {
        "name": "Shop To Home",
        "wikidata": null
      },
      "category": null,
      "category_hierarchy": [],
      "confidence": 0.2772506773471832,
      "distance_m": 0.1,
      "emails": [],
      "id": "eb919c25-e837-4af4-9d70-e042804f03b3",
      "latitude": 40.748399,
      "longitude": -73.985699,
      "name": "Shop To Home",
      "operating_status": null,
      "phones": [
        "+12127363100"
      ],
      "socials": [
        "https://www.facebook.com/1302646262939055"
      ],
      "sources": [
        {
          "dataset": "meta",
          "license": "CDLA-Permissive-2.0",
          "property": null,
          "record_id": "1302646262939055",
          "update_time": "2026-11-02T00:00:00.000Z"
        }
      ],
      "version": 1,
      "websites": []
    }
  ],
  "radius_m": 500,
  "release": "2026-12-16.0",
  "total_matches": 24151
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_matches` | The total number of matching places found within the specified search radius. |
| `radius_m` | The search radius applied for the query in meters. |
| `places[].id` | The unique GERS identifier assigned to the place record. |
| `places[].name` | The primary name of the place or business. |
| `places[].distance_m` | The straight-line distance from the query center coordinates to the place in meters. |
| `places[].confidence` | A reliability score between 0 and 1 indicating data certainty. |
| `places[].category_hierarchy[]` | The hierarchical taxomony path for the place category from broad group to specific subtype. |
| `places[].operating_status` | The operational state of the place, such as 'open', or null if unspecified. |
| `places[].addresses[].freeform` | The unparsed street address line for the place location. |
| `places[].sources[].license` | The open data license governing the specific source dataset record. |

### Notes

- The search radius defaults to 500 meters and accepts values between 1 and 2000 meters.
- If no matching places exist within the radius, the endpoint returns a not_found response.
- Multiple categories can be supplied as comma-separated values, matching against primary, basic, and alternate category taxonomies.
- To search within rectangular map bounds instead of a radial distance, use [overture-maps/places-in-bbox](/apis/overture-maps/places-in-bbox).
- Data comes from Overture Maps and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/overture-maps/places-nearby.json`](../../../catalog/models/overture-maps/places-nearby.json) · Store page: https://www.sandbase.ai/model/overture-maps/places-nearby
