# Natural Hazards Significant Earthquakes API: pricing, parameters and code examples

`natural-hazards/significant-earthquakes` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fsignificant-earthquakes#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List earthquakes classified as significant by the USGS across a designated timeframe such as the past hour, day, week, or month. Filter entries by period and specify the number of records returned.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.012 |
| limit=100 | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fsignificant-earthquakes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fsignificant-earthquakes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/significant-earthquakes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/significant-earthquakes', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/significant-earthquakes", {});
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
	result, err := c.Run(ctx, "natural-hazards/significant-earthquakes", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/significant-earthquakes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `period` | string |  | hour, day, week or month (default). Short periods are often empty.  |

## Details

This endpoint returns seismic events flagged as significant by the USGS over a chosen interval. Users can specify a time period between one hour and one month, along with a row limit. The output provides event locations, coordinates, magnitudes, impact metrics, and alert statuses.

### Use cases

- Track recent high-impact global seismic events across the past month.
- Display significant earthquake alerts and tsunami flags on an analytical dashboard.
- Correlate reported felt intensity and shaking severity with recorded magnitudes.
- Review historical seismic significance scores for geographical risk research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/significant-earthquakes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `period` | string | No | hour, day, week or month (default). Short periods are often empty. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "significant_earthquakes",
  "count": 18,
  "platform": "natural_hazards",
  "results": [
    {
      "alert_level": "yellow",
      "attribution": "Earthquake data provided by U.S. Geological Survey (https://earthquake.usgs.gov); not an official USGS product or endorsement.",
      "collected_at": "2026-12-27T14:53:47+00:00",
      "depth_km": 10,
      "event_id": "us7000u7bn",
      "event_type": "earthquake",
      "felt_count": 16,
      "has_tsunami_alert": false,
      "latitude": 38.91,
      "license": "US-Public-Domain",
      "longitude": 43.7259,
      "magnitude": 5.8,
      "magnitude_type": "mww",
      "mmi": 7.97,
      "occurred_at": "2026-12-19T21:36:22+00:00",
      "place": "34 km ESE of Erciş, Turkey",
      "platform": "natural_hazards",
      "rank": 1,
      "significance": 662,
      "source": "usgs",
      "status": "reviewed",
      "title": "M 5.8 - 34 km ESE of Erciş, Turkey",
      "total_count": 18,
      "updated_at": "2026-12-23T18:14:21+00:00",
      "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000u7bn"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of earthquake records returned in the current response. |
| `results[].event_id` | The unique identifier assigned to the seismic event by the reporting agency. |
| `results[].place` | The descriptive geographical location or region nearest to the epicenter. |
| `results[].magnitude` | The measured earthquake magnitude. |
| `results[].latitude` | The geographic latitude coordinate of the epicenter. |
| `results[].longitude` | The geographic longitude coordinate of the epicenter. |
| `results[].depth_km` | The depth of the earthquake focus measured in kilometers. |
| `results[].alert_level` | The hazard alert level color associated with the earthquake's impact. |
| `results[].has_tsunami_alert` | A boolean indicating whether a tsunami alert accompanied the event. |
| `results[].significance` | A numeric rating calculated from magnitude, felt reports, and estimated impact. |

### Notes

- The period parameter accepts 'hour', 'day', 'week', or 'month', defaulting to 'month'.
- Shorter timeframes like 'hour' or 'day' frequently contain zero events due to the rarity of significant quakes.
- The limit parameter controls row counts from 1 to 100, defaulting to 100 without support for pagination offsets.
- The data is provided for informational contexts and must not guide safety, evacuation, or navigation decisions.

### Pricing

$0.012 per block of 100 rows: the default 100 rows cost $0.012, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/significant-earthquakes.json`](../../../catalog/models/natural-hazards/significant-earthquakes.json) · Store page: https://www.sandbase.ai/model/natural-hazards/significant-earthquakes
