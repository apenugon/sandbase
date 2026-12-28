# Overture Maps Places In Bbox API: pricing, parameters and code examples

`overture-maps/places-in-bbox` · data API · Overture Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/overture-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=overture-maps%2Fplaces-in-bbox#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Enumerate POIs in an area: every restaurant in a neighbourhood, all gas stations in a town, business listings across a county page by page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=overture-maps%2Fplaces-in-bbox#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=overture-maps%2Fplaces-in-bbox#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "overture-maps/places-in-bbox", "max_latitude": 40.75, "max_longitude": -73.98, "min_latitude": 40.745, "min_longitude": -73.99}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('overture-maps/places-in-bbox', {'max_latitude': 40.75, 'max_longitude': -73.98, 'min_latitude': 40.745, 'min_longitude': -73.99})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("overture-maps/places-in-bbox", {
  "max_latitude": 40.75,
  "max_longitude": -73.98,
  "min_latitude": 40.745,
  "min_longitude": -73.99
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
	result, err := c.Run(ctx, "overture-maps/places-in-bbox", sandbase.Params{
		"max_latitude": 40.75,
		"max_longitude": -73.98,
		"min_latitude": 40.745,
		"min_longitude": -73.99,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/overture-maps/places-in-bbox` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string |  | Case-insensitive substring of the place name or brand name.  |
| `limit` | number |  | Maximum places per page. Default 100.  |
| `cursor` | string |  | next_cursor from the previous page (opaque). Pass the same box and filters as the first page.  |
| `category` | string |  | Overture category code, or several separated by commas (any matches), matched against the basic category, the primary category, every level of its hierarchy and alternates (coffee_shop, restaurant, hotel, airport,…  |
| `open_only` | boolean |  | Drop places marked permanently or temporarily closed. Default false.  |
| `max_latitude` | number | yes | North edge.  |
| `min_latitude` | number | yes | South edge.  |
| `max_longitude` | number | yes | East edge.  |
| `min_longitude` | number | yes | West edge.  |
| `min_confidence` | number |  | Drop places whose confidence is below this (0 to 1). 0.7 keeps mostly verified places.  |

## Details

This API returns points of interest located within a rectangular bounding box defined by minimum and maximum latitude and longitude coordinates. Queries can be filtered by category code, name substring, minimum confidence score, and operational status. Results are returned page by page with details including coordinates, addresses, contact information, and taxonomic categories.

### Use cases

- Collecting all restaurants and cafes within a specific city neighborhood.
- Mapping every active gas station along a defined highway corridor.
- Exporting local healthcare facilities across a designated county.
- Populating a custom map viewport with verified commercial business listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/overture-maps/places-in-bbox" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 5, "max_latitude": 40.75, "max_longitude": -73.98, "min_latitude": 40.745, "min_longitude": -73.99}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Overture category code, or several separated by commas (any matches), matched against the basic category, the primary category, every level of its hierarchy and alternates (coffee_shop, restaurant, hotel, airport, hospital; top levels such as food_and_drink, lodging, shopping, health_care). Legacy top-level names such as accommodation map to the current code. Spaces and hyphens count as underscores; case-insensitive. |
| `cursor` | string | No | next_cursor from the previous page (opaque). Pass the same box and filters as the first page. |
| `limit` | number | No | Maximum places per page. Default 100. |
| `max_latitude` | number | Yes | North edge. |
| `max_longitude` | number | Yes | East edge. |
| `min_confidence` | number | No | Drop places whose confidence is below this (0 to 1). 0.7 keeps mostly verified places. |
| `min_latitude` | number | Yes | South edge. |
| `min_longitude` | number | Yes | West edge. |
| `name` | string | No | Case-insensitive substring of the place name or brand name. |
| `open_only` | boolean | No | Drop places marked permanently or temporarily closed. Default false. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "© OpenStreetMap contributors, © Overture Maps Foundation. Places data is CDLA-Permissive-2.0, Foursquare-sourced records Apache-2.0; each record lists its so...",
  "bbox": [
    -73.99
  ],
  "count": 5,
  "next_cursor": "323032362d31322d31362e307c2d37332e39393030302c34302e37343530302c2d37332e39383030302c34302e37353030307c307c35",
  "observed_at_ms": 1798333270388,
  "places": [
    {
      "addresses": [
        {
          "country": "US",
          "freeform": "450 7th Ave Ste 1904",
          "locality": "New York",
          "postcode": "10123",
          "region": "US-NY"
        }
      ],
      "basic_category": "attorney_or_law_firm",
      "brand": null,
      "category": "estate_planning_law",
      "category_hierarchy": [
        "services_and_business"
      ],
      "confidence": 0.9199122190475464,
      "emails": [],
      "id": "fce0d008-04ef-44f9-9df3-8378d78c0d52",
      "latitude": 40.749716,
      "longitude": -73.986949,
      "name": "Burner Prudenti Law, P.C.",
      "operating_status": "open",
      "phones": [],
      "socials": [],
      "sources": [
        {
          "dataset": "Microsoft",
          "license": "CDLA-Permissive-2.0",
          "property": null,
          "record_id": "2251799818828334",
          "update_time": "2025-09-25T12:29:42.660Z"
        }
      ],
      "version": 8,
      "websites": [
        "https://burnerlaw.com/contact/new-york/"
      ]
    }
  ],
  "release": "2026-12-16.0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_cursor` | Opaque pagination string to pass in the cursor parameter of the next request, or null when all results are retrieved. |
| `count` | Number of place records returned in the current page. |
| `places[].id` | Unique UUID identifying the place record. |
| `places[].name` | Name or brand name of the place. |
| `places[].latitude` | WGS 84 latitude coordinate in decimal degrees. |
| `places[].longitude` | WGS 84 longitude coordinate in decimal degrees. |
| `places[].category` | Specific Overture category code assigned to the place. |
| `places[].category_hierarchy[]` | Hierarchical category chain ordered from broadest category down to the primary classification. |
| `places[].confidence` | Calculated reliability score between 0 and 1, where higher values indicate verified or corroborated records. |
| `places[].addresses[].freeform` | Full street address line, including building number, street name, and suite or unit number if present. |

### Notes

- Bounding boxes can be up to 100 km on a side; boxes crossing the 180-degree meridian must be divided into two separate requests.
- Each call scans a bounded number of map tiles, which means a page in dense areas may return fewer places than the specified limit while still returning a valid next_cursor.
- Requests return not_found if no places match, or invalid_input on the first page if the tile scan limit is reached without finding a match, which requires narrowing the box or loosening filters.
- To search around a center point with a radius instead of a box, use [overture-maps/places-nearby](/apis/overture-maps/places-nearby).
- Data comes from Overture Maps and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/overture-maps/places-in-bbox.json`](../../../catalog/models/overture-maps/places-in-bbox.json) · Store page: https://www.sandbase.ai/model/overture-maps/places-in-bbox
