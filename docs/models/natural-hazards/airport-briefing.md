# Natural Hazards Airport Weather Summary API: pricing, parameters and code examples

`natural-hazards/airport-briefing` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fairport-briefing#inspect)

**Price:** $0.001249 per run in this example (actual price may vary) · **Modes:** sync

Look up current weather observations and terminal forecasts for an airport using its IATA or ICAO code. Returns raw and parsed METAR and TAF data along with airfield location details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fairport-briefing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fairport-briefing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/airport-briefing", "airport_code": "PVG"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/airport-briefing', {'airport_code': 'PVG'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/airport-briefing", {
  "airport_code": "PVG"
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
	result, err := c.Run(ctx, "natural-hazards/airport-briefing", sandbase.Params{
		"airport_code": "PVG",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/airport-briefing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `airport_code` | string | yes | One ICAO code such as ZSPD or IATA code such as PVG. An unknown airport returns an empty result.  |

## Details

This endpoint returns current aviation weather reports for a single airport, including raw METAR and TAF reports, flight categories, and decoded weather metrics. The request requires a single IATA or ICAO airport identifier. All returned weather data is intended for reference only and not for flight planning or safety operations.

### Use cases

- Display current surface weather conditions and flight categories on transit dashboards.
- Monitor wind speed, temperature, and visibility readings across regional airfields.
- Inspect raw METAR and TAF text reports for operational weather analysis.
- Track barometric pressure and dew point values for environmental monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/airport-briefing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"airport_code": "PVG"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `airport_code` | string | Yes | One ICAO code such as ZSPD or IATA code such as PVG. An unknown airport returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "airport_briefing",
  "platform": "natural_hazards",
  "results": {
    "airport_name": "Shanghai Pudong International Airport",
    "altimeter_hpa": 1028,
    "attribution": "Aviation weather data from NOAA Aviation Weather Center (https://aviationweather.gov); for informational reference, not an official flight briefing product.",
    "collected_at": "2026-12-27T14:54:01+00:00",
    "country_code": "CN",
    "dewpoint_c": -6,
    "elevation_ft": 13,
    "flight_category": "VFR",
    "iata": "PVG",
    "icao": "ZSPD",
    "latitude": 31.1434,
    "license": "US-Public-Domain",
    "longitude": 121.805,
    "metar_raw": "METAR ZSPD 271430Z 18002MPS 150V220 CAVOK M01/M06 Q1028 NOSIG",
    "metar_report_at": "2026-12-27T14:30:00+00:00",
    "municipality": "Shanghai (Pudong)",
    "platform": "natural_hazards",
    "source": "noaa_awc",
    "taf_issue_at": "2026-12-27T09:03:00+00:00",
    "taf_raw": "TAF ZSPD 270903Z 2712/2818 25004MPS 8000 SCT030 TX11/2806Z TN00/2722Z TN02/2818Z",
    "temp_c": -1,
    "visibility_miles": "6+",
    "wind_dir_deg": 180,
    "wind_speed_kt": 4
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.airport_name` | Official name of the airport. |
| `results.flight_category` | Operational flight rules category, such as VFR or IFR. |
| `results.metar_raw` | Raw METAR surface observation text report. |
| `results.taf_raw` | Raw Terminal Aerodrome Forecast text report. |
| `results.temp_c` | Current air temperature in degrees Celsius. |
| `results.dewpoint_c` | Current dew point temperature in degrees Celsius. |
| `results.wind_speed_kt` | Reported wind speed in knots. |
| `results.visibility_miles` | Reported surface horizontal visibility in statute miles. |

### Notes

- The airport_code parameter accepts either a 3-letter IATA code or a 4-letter ICAO code.
- Supplying an unknown or invalid airport code returns an empty result.
- Reported data is intended for informational reference only and must not be used for navigation or flight planning.

### Pricing

$0.001249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/airport-briefing.json`](../../../catalog/models/natural-hazards/airport-briefing.json) · Store page: https://www.sandbase.ai/model/natural-hazards/airport-briefing
