# Natural Hazards Earthquake Details API: pricing, parameters and code examples

`natural-hazards/earthquake-detail` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fearthquake-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get seismic metrics, shaking intensity, and event metadata for an individual earthquake using its unique event identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fearthquake-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fearthquake-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/earthquake-detail", "event_id": "us7000u7bn"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/earthquake-detail', {'event_id': 'us7000u7bn'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/earthquake-detail", {
  "event_id": "us7000u7bn"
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
	result, err := c.Run(ctx, "natural-hazards/earthquake-detail", sandbase.Params{
		"event_id": "us7000u7bn",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/earthquake-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event_id` | string | yes | USGS event identifier such as us7000u7bn, the event_id on earthquakes rows, or an earthquake.usgs.gov event link. An unknown event returns an empty result.  |

## Details

This endpoint returns detailed measurements for a single earthquake, including magnitude, hypocenter depth, geographic coordinates, and shaking intensity. It requires a specific earthquake event identifier or event URL as input. Querying an unrecognized identifier yields an empty result.

### Use cases

- Display detailed shaking metrics and felt report counts on hazard tracking dashboards.
- Retrieve geographic coordinates and focal depth for seismic impact analysis.
- Check whether a specific seismic event triggered a tsunami alert.
- Assess event significance ratings and alert levels for geological research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/earthquake-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "us7000u7bn"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | USGS event identifier such as us7000u7bn, the event_id on earthquakes rows, or an earthquake.usgs.gov event link. An unknown event returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "earthquake_detail",
  "platform": "natural_hazards",
  "results": {
    "alert_level": "yellow",
    "attribution": "Earthquake data provided by U.S. Geological Survey (https://earthquake.usgs.gov); not an official USGS product or endorsement.",
    "cdi": 7.6,
    "collected_at": "2026-12-27T14:53:44+00:00",
    "depth_km": 10,
    "event_id": "us7000u7bn",
    "event_type": "earthquake",
    "felt_count": 16,
    "gap": 54,
    "has_tsunami_alert": false,
    "latitude": 38.91,
    "license": "US-Public-Domain",
    "longitude": 43.7259,
    "magnitude": 5.8,
    "magnitude_type": "mww",
    "mmi": 7.97,
    "network": "us",
    "occurred_at": "2026-12-19T21:36:22+00:00",
    "place": "34 km ESE of Erciş, Turkey",
    "platform": "natural_hazards",
    "product_types": [
      "dyfi"
    ],
    "rms": 0.77,
    "significance": 662,
    "source": "usgs",
    "station_count": 78,
    "status": "reviewed",
    "title": "M 5.8 - 34 km ESE of Erciş, Turkey",
    "updated_at": "2026-12-23T18:14:21+00:00",
    "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us7000u7bn"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.event_id` | Unique alphanumeric identifier for the seismic event. |
| `results.magnitude` | Calculated size of the earthquake. |
| `results.magnitude_type` | Algorithm or scale used to calculate the reported magnitude. |
| `results.place` | Textual description of the geographic location relative to nearby landmarks. |
| `results.depth_km` | Hypocenter depth measured in kilometers beneath the surface. |
| `results.mmi` | Maximum estimated instrumental shaking intensity on the Modified Mercalli Intensity scale. |
| `results.felt_count` | Total number of citizen reports submitted regarding felt shaking. |
| `results.has_tsunami_alert` | Boolean flag indicating whether an alert for a tsunami was issued. |
| `results.product_types[]` | Identifier for a specific scientific dataset or report generated for the event. |

### Notes

- The event_id parameter accepts either standard USGS identifiers like 'us7000u7bn' or full event URLs.
- Unknown or missing event identifiers return an empty result.
- Information is for reference only and should not guide emergency evacuation or navigation decisions.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/earthquake-detail.json`](../../../catalog/models/natural-hazards/earthquake-detail.json) · Store page: https://www.sandbase.ai/model/natural-hazards/earthquake-detail
