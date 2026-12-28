# Natural Hazards Earthquake Statistics API: pricing, parameters and code examples

`natural-hazards/earthquake-stats` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fearthquake-stats#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get earthquake counts grouped by magnitude range and alert status over recent days or a defined date window.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fearthquake-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fearthquake-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/earthquake-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/earthquake-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/earthquake-stats", {});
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
	result, err := c.Run(ctx, "natural-hazards/earthquake-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/earthquake-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | integer |  | How many days to count, 1 to 30; 7 when left out. Use the two dates for longer periods.  |
| `end_date` | string |  | Last day to count, YYYY-MM-DD, UTC, included; pass it with start_date.  |
| `start_date` | string |  | First day to count, YYYY-MM-DD, UTC; it replaces days.  |
| `min_magnitude` | string |  | Count only this magnitude and above, 0 to 10; 4 when left out.  |

## Details

This endpoint returns aggregated seismic metrics, including magnitude bucket counts, tsunami warnings, and details on the strongest recorded tremor. Users can query by a rolling window of up to 30 days or specify explicit UTC start and end dates with an optional minimum magnitude filter.

### Use cases

- Track global seismic activity trends across custom date intervals for research dashboards.
- Monitor weekly counts of earthquakes exceeding magnitude 5.0.
- Display recent tsunami alert tallies and high-severity warnings on informational screens.
- Identify the location and magnitude of the strongest seismic event in a specified timeframe.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/earthquake-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `days` | integer | No | How many days to count, 1 to 30; 7 when left out. Use the two dates for longer periods. |
| `end_date` | string | No | Last day to count, YYYY-MM-DD, UTC, included; pass it with start_date. |
| `min_magnitude` | string | No | Count only this magnitude and above, 0 to 10; 4 when left out. |
| `start_date` | string | No | First day to count, YYYY-MM-DD, UTC; it replaces days. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "earthquake_stats",
  "platform": "natural_hazards",
  "results": {
    "attribution": "Earthquake data provided by U.S. Geological Survey (https://earthquake.usgs.gov); not an official USGS product or endorsement.",
    "collected_at": "2026-12-27T14:53:45+00:00",
    "license": "US-Public-Domain",
    "mag_5_to_6_count": 34,
    "mag_6_to_7_count": 0,
    "mag_7_plus_count": 0,
    "mag_below_5_count": 123,
    "max_magnitude": 5.8,
    "min_magnitude": 4,
    "orange_red_alert_count": 0,
    "platform": "natural_hazards",
    "sampled_event_count": 157,
    "source": "usgs",
    "start_date": "2026-12-20",
    "strongest_event_id": "us7000u7ci",
    "strongest_place": "South Sandwich Islands region",
    "tsunami_alert_count": 3
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.sampled_event_count` | Total number of earthquake events analyzed for the selected timeframe. |
| `results.max_magnitude` | Highest recorded earthquake magnitude within the analyzed sample. |
| `results.min_magnitude` | Minimum magnitude threshold applied to the query. |
| `results.mag_below_5_count` | Count of analyzed earthquakes with magnitudes lower than 5.0. |
| `results.mag_5_to_6_count` | Count of analyzed earthquakes with magnitudes from 5.0 to 6.0. |
| `results.strongest_event_id` | Unique system identifier for the largest earthquake in the sample. |
| `results.strongest_place` | Geographic description of the epicenter for the largest earthquake. |
| `results.tsunami_alert_count` | Number of analyzed earthquakes that generated a tsunami alert. |
| `results.orange_red_alert_count` | Number of analyzed earthquakes assigned an orange or red alert level. |

### Notes

- The query evaluates at most the 500 strongest events; if sampled_event_count reaches 500, increase min_magnitude or shorten the query duration.
- Define a time window using days (integer between 1 and 30, defaults to 7) or supply both start_date and end_date in YYYY-MM-DD UTC format.
- The min_magnitude parameter accepts values between 0 and 10 and defaults to 4 when omitted.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/earthquake-stats.json`](../../../catalog/models/natural-hazards/earthquake-stats.json) · Store page: https://www.sandbase.ai/model/natural-hazards/earthquake-stats
