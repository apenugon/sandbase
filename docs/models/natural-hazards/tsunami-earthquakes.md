# Natural Hazards Earthquakes With Tsunami Flag API: pricing, parameters and code examples

`natural-hazards/tsunami-earthquakes` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Ftsunami-earthquakes#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List earthquakes flagged by the USGS for potential oceanic association based on lookback days and minimum magnitude thresholds.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.012 |
| limit=100 | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Ftsunami-earthquakes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Ftsunami-earthquakes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/tsunami-earthquakes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/tsunami-earthquakes', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/tsunami-earthquakes", {});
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
	result, err := c.Run(ctx, "natural-hazards/tsunami-earthquakes", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/tsunami-earthquakes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | integer |  | How many days to look back, 1 to 730; 365 when left out.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `min_magnitude` | string |  | Smallest magnitude, 0 to 10; 5 when left out.  |

## Details

This endpoint retrieves seismic events marked with a tsunami flag from the USGS catalog. Users can filter events by setting a time window up to 730 days and choosing a minimum magnitude cutoff. Each record includes coordinates, depth, magnitude, intensity assessments, and alert indicators.

### Use cases

- Analyze historical seismic activity in oceanic trenches to assess regional hazard patterns.
- Filter high-magnitude offshore seismic events for display on oceanographic research dashboards.
- Correlate offshore tremor data with marine sensor stations during post-event evaluations.
- Inspect global alert levels and ground shaking metrics for insurance risk exposure studies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/tsunami-earthquakes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `days` | integer | No | How many days to look back, 1 to 730; 365 when left out. |
| `min_magnitude` | string | No | Smallest magnitude, 0 to 10; 5 when left out. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tsunami_earthquakes",
  "count": 20,
  "platform": "natural_hazards",
  "results": [
    {
      "alert_level": "green",
      "attribution": "Earthquake data provided by U.S. Geological Survey (https://earthquake.usgs.gov); not an official USGS product or endorsement.",
      "collected_at": "2026-12-27T14:53:46+00:00",
      "depth_km": 118.503,
      "event_id": "us7000u7qu",
      "event_type": "earthquake",
      "has_tsunami_alert": true,
      "latitude": 52.2169,
      "license": "US-Public-Domain",
      "longitude": -174.9995,
      "magnitude": 5.5,
      "magnitude_type": "mb",
      "mmi": 3.534,
      "occurred_at": "2026-12-21T20:47:04+00:00",
      "place": "54 km W of Atka, Alaska",
      "platform": "natural_hazards",
      "rank": 1,
      "significance": 465,
      "source": "usgs",
      "status": "reviewed",
      "title": "M 5.5 - 54 km W of Atka, Alaska",
      "total_count": 20,
      "updated_at": "2026-12-26T20:57:05+00:00",
      "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000u7qu"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].event_id` | Unique identifier assigned to the earthquake by the monitoring network. |
| `results[].magnitude` | Reported magnitude value of the seismic event. |
| `results[].place` | Text description of the geographic location relative to nearby landmarks. |
| `results[].latitude` | Latitude coordinate of the earthquake epicenter in decimal degrees. |
| `results[].longitude` | Longitude coordinate of the earthquake epicenter in decimal degrees. |
| `results[].depth_km` | Depth of the earthquake hypocenter in kilometers. |
| `results[].has_tsunami_alert` | Boolean indicator showing whether the event carries a tsunami evaluation flag. |
| `results[].alert_level` | USGS PAGER impact alert classification such as green or yellow. |
| `results[].occurred_at` | Timestamp indicating when the event took place in UTC. |
| `results[].significance` | Calculated event significance score based on magnitude, felt reports, and ground motion. |

### Notes

- The tsunami flag denotes large oceanic seismic activity and does not confirm that a tsunami took place.
- The limit parameter accepts values from 1 to 100, and the endpoint does not offer pagination.
- The days parameter ranges from 1 to 730 and defaults to 365 when omitted.
- This data is for informational review only and must not guide navigation, evacuation, or safety actions.

### Pricing

$0.012 per block of 100 rows: the default 100 rows cost $0.012, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/tsunami-earthquakes.json`](../../../catalog/models/natural-hazards/tsunami-earthquakes.json) · Store page: https://www.sandbase.ai/model/natural-hazards/tsunami-earthquakes
