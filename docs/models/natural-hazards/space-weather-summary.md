# Natural Hazards Space Weather Summary API: pricing, parameters and code examples

`natural-hazards/space-weather-summary` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fspace-weather-summary#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get current space weather conditions including solar storm scales, solar wind speed, the planetary Kp index, and recent alert summaries without passing input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fspace-weather-summary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fspace-weather-summary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/space-weather-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/space-weather-summary', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/space-weather-summary", {});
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
	result, err := c.Run(ctx, "natural-hazards/space-weather-summary", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/space-weather-summary` with the body above minus `model`.

## Details

This API returns real-time space weather measurements, including geomagnetic storm, solar radiation, and radio blackout scale ratings. It also provides solar wind speeds, recent planetary Kp indices, and brief summaries of recent alerts. The request requires no input parameters or request body fields.

### Use cases

- Display current space weather scales and solar wind metrics on an environmental monitoring dashboard.
- Track geomagnetic storm activity to anticipate potential high-frequency radio communication disruptions.
- Monitor real-time planetary Kp index values for aurora visibility forecasts.
- Inspect the newest space weather alert notifications issued for solar energetic particle events.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/space-weather-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "space_weather_summary",
  "platform": "natural_hazards",
  "results": {
    "attribution": "Space weather data from NOAA Space Weather Prediction Center (https://www.swpc.noaa.gov); not an official NOAA endorsement.",
    "collected_at": "2026-12-27T14:53:57+00:00",
    "geomagnetic_storm_scale": 0,
    "latest_kp_index": 1.33,
    "latest_kp_recorded_at": "2026-12-27T09:00:00+00:00",
    "license": "US-Public-Domain",
    "platform": "natural_hazards",
    "radio_blackout_scale": 0,
    "recent_alert_count": 68,
    "recent_alerts": [
      {
        "issue_datetime": "2026-12-27T07:23:42+00:00",
        "product_id": "EF3A",
        "summary": "Space Weather Message Code: ALTEF3\r\nSerial Number: 3794\r\nIssue Time: 2026 Dec 27 0723 UTC\r\n\r\nCONTINUED ALERT: Electron 2MeV Integral Flux exceeded 1,000pfu\nC..."
      }
    ],
    "scale_date": "2026-12-27",
    "solar_radiation_scale": 0,
    "solar_wind_recorded_at": "2026-12-27T14:48:00+00:00",
    "solar_wind_speed_kms": 393,
    "source": "noaa_swpc"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.geomagnetic_storm_scale` | Current geomagnetic storm scale level on the NOAA G-scale. |
| `results.solar_radiation_scale` | Current solar radiation storm scale level on the NOAA S-scale. |
| `results.radio_blackout_scale` | Current radio blackout scale level on the NOAA R-scale. |
| `results.latest_kp_index` | Most recently recorded planetary Kp index value. |
| `results.solar_wind_speed_kms` | Observed solar wind speed expressed in kilometers per second. |
| `results.recent_alerts[].product_id` | Identifier code for the issued space weather product alert. |
| `results.recent_alerts[].summary` | Excerpts from the notification message describing the alert condition. |
| `results.collected_at` | Timestamp indicating when the summary metrics were gathered in UTC. |

### Notes

- The endpoint expects an empty JSON object with no required request parameters.
- Recent alert summaries contain truncated alert messages rather than the full alert body.
- Space weather scales report integer ratings corresponding to NOAA standard disturbance levels.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/space-weather-summary.json`](../../../catalog/models/natural-hazards/space-weather-summary.json) · Store page: https://www.sandbase.ai/model/natural-hazards/space-weather-summary
