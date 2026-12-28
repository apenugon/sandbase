# Natural Hazards Earthquake Search API: pricing, parameters and code examples

`natural-hazards/earthquakes` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fearthquakes#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Search global earthquake records by magnitude, location, alert level, and date range.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fearthquakes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fearthquakes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/earthquakes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/earthquakes', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/earthquakes", {});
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
	result, err := c.Run(ctx, "natural-hazards/earthquakes", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/earthquakes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | newest (default), oldest, strongest or weakest.  |
| `end_date` | string |  | Last day, YYYY-MM-DD, UTC, included.  |
| `latitude` | string |  | Latitude of the center point, -90 to 90; pass it with longitude.  |
| `longitude` | string |  | Longitude of the center point, -180 to 180; pass it with latitude.  |
| `radius_km` | string |  | Distance from the center point in kilometers, 1 to 20001; 500 when left out.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, YYYY-MM-DD, UTC; the last 30 days when left out. Older events work too, but those before 1970 have no time.  |
| `alert_level` | string |  | USGS damage alert level: green, yellow, orange or red.  |
| `max_magnitude` | string |  | Largest magnitude, 0 to 10; not below the smallest one.  |
| `min_magnitude` | string |  | Smallest magnitude, 0 to 10; 4 when left out.  |

## Details

This endpoint returns seismic events worldwide, defaulting to magnitude 4.0 and higher from the past 30 days. You can filter results by geographic coordinates, radius, magnitude range, damage alert level, and date bounds. Responses return 20 records per page alongside a pagination token for subsequent calls.

### Use cases

- Track recent seismic activity near specific coordinates within a custom kilometer radius.
- Filter historical earthquake events by minimum magnitude and alert level for geological research.
- Monitor global earthquakes that triggered tsunami warnings across a selected date window.
- Retrieve focal depth and place descriptions to assess regional tremor exposure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/earthquakes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `alert_level` | string | No | USGS damage alert level: green, yellow, orange or red. |
| `end_date` | string | No | Last day, YYYY-MM-DD, UTC, included. |
| `latitude` | string | No | Latitude of the center point, -90 to 90; pass it with longitude. |
| `longitude` | string | No | Longitude of the center point, -180 to 180; pass it with latitude. |
| `max_magnitude` | string | No | Largest magnitude, 0 to 10; not below the smallest one. |
| `min_magnitude` | string | No | Smallest magnitude, 0 to 10; 4 when left out. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `radius_km` | string | No | Distance from the center point in kilometers, 1 to 20001; 500 when left out. |
| `sort` | string | No | newest (default), oldest, strongest or weakest. |
| `start_date` | string | No | First day, YYYY-MM-DD, UTC; the last 30 days when left out. Older events work too, but those before 1970 have no time. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "earthquakes",
  "count": 20,
  "next_page_token": "pt1.2YGgNv3FGcfUvbvntbizZo943rqtRL5f4ETuqOk0aitbxG93pCw-Na4tNxVJR7osL43oNCB4NWmJ0v2HCgXxqRODKInOqB8V6x0uFKy32jBkRhKraDKIfhdzlSdOZvuNY6Ru6vgwYQpvoqmiYFZdwtvmL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "natural_hazards",
  "results": [
    {
      "attribution": "Earthquake data provided by U.S. Geological Survey (https://earthquake.usgs.gov); not an official USGS product or endorsement.",
      "collected_at": "2026-12-27T14:53:42+00:00",
      "depth_km": 10,
      "event_id": "us7000u8tp",
      "event_type": "earthquake",
      "felt_count": 4,
      "has_tsunami_alert": false,
      "latitude": 32.9329,
      "license": "US-Public-Domain",
      "longitude": 76.3612,
      "magnitude": 4.9,
      "magnitude_type": "mb",
      "occurred_at": "2026-12-27T12:29:03+00:00",
      "place": "47 km NNE of Chamba, India",
      "platform": "natural_hazards",
      "rank": 1,
      "significance": 371,
      "source": "usgs",
      "status": "reviewed",
      "title": "M 4.9 - 47 km NNE of Chamba, India",
      "updated_at": "2026-12-27T13:52:19+00:00",
      "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000u8tp"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of earthquake records returned in the current page. |
| `next_page_token` | The token passed into subsequent queries to retrieve the next page of results. |
| `results[].event_id` | The unique identifier assigned to the seismic event. |
| `results[].magnitude` | The measured size or strength of the earthquake. |
| `results[].place` | The plain-text geographical location description of the epicenter. |
| `results[].occurred_at` | The UTC date and time when the earthquake occurred. |
| `results[].depth_km` | The depth of the earthquake below the surface in kilometers. |
| `results[].has_tsunami_alert` | Indicates whether a tsunami warning was issued for the event. |

### Notes

- Pass the next_page_token value as page_token to fetch the next page while keeping all other parameters unchanged.
- When omitted, min_magnitude defaults to 4 and start_date defaults to the last 30 days.
- Events recorded before 1970 do not include an occurred_at timestamp.
- Latitude and longitude must be supplied together, with radius_km defaulting to 500.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/earthquakes.json`](../../../catalog/models/natural-hazards/earthquakes.json) · Store page: https://www.sandbase.ai/model/natural-hazards/earthquakes
