# Natural Hazards Airport Weather Reports API: pricing, parameters and code examples

`natural-hazards/airport-weather` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fairport-weather#inspect)

**Price:** $0.010188 per run in this example (actual price may vary) · **Modes:** sync

Get current METAR weather observations or TAF forecasts for up to 20 airport locations specified by ICAO code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fairport-weather#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fairport-weather#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/airport-weather", "icao_codes": "ZSPD,KJFK"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/airport-weather', {'icao_codes': 'ZSPD,KJFK'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/airport-weather", {
  "icao_codes": "ZSPD,KJFK"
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
	result, err := c.Run(ctx, "natural-hazards/airport-weather", sandbase.Params{
		"icao_codes": "ZSPD,KJFK",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/airport-weather` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `icao_codes` | string | yes | 1 to 20 ICAO codes separated by commas, such as ZSPD,KJFK; find them with airports.  |
| `report_type` | string |  | metar for the observation (default) or taf for the forecast.  |

## Details

This endpoint returns current weather conditions and forecasts for requested airport stations. Provide between 1 and 20 comma-separated ICAO identifiers along with an optional report type. Stations lacking active weather reports are omitted from the response.

### Use cases

- Display real-time meteorological observations on an aviation tracking dashboard.
- Check wind speed, direction, and barometric pressure across multiple international airfields.
- Review visibility thresholds and flight categories prior to flight simulator sessions.
- Archive raw observation strings for atmospheric research and pattern analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/airport-weather" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"icao_codes": "ZSPD,KJFK"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `icao_codes` | string | Yes | 1 to 20 ICAO codes separated by commas, such as ZSPD,KJFK; find them with airports. |
| `report_type` | string | No | metar for the observation (default) or taf for the forecast. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "airport_weather",
  "count": 2,
  "platform": "natural_hazards",
  "results": [
    {
      "altimeter_hpa": 1028.9,
      "attribution": "Aviation weather data from NOAA Aviation Weather Center (https://aviationweather.gov); for informational reference, not an official flight briefing product.",
      "collected_at": "2026-12-27T14:53:53+00:00",
      "dewpoint_c": 2.2,
      "elevation_m": 3,
      "flight_category": "VFR",
      "icao": "KJFK",
      "latitude": 40.6392,
      "license": "US-Public-Domain",
      "longitude": -73.7639,
      "platform": "natural_hazards",
      "rank": 1,
      "raw_report": "METAR KJFK 271351Z 21004KT 10SM FEW180 BKN220 06/02 A3038 RMK AO2 SLP287 T00560022 $",
      "report_at": "2026-12-27T14:00:00+00:00",
      "report_type": "metar",
      "sky_cover": "BKN",
      "source": "noaa_awc",
      "station_name": "New York/JF Kennedy Intl, NY, US",
      "temp_c": 5.6,
      "visibility_miles": "10+",
      "wind_dir_deg": 210,
      "wind_speed_kt": 4
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of airport reports included in the response. |
| `results[].icao` | The four-letter ICAO station identifier for the airport. |
| `results[].flight_category` | The flight category based on current ceiling and visibility, such as VFR. |
| `results[].raw_report` | The raw, unparsed weather observation or forecast text. |
| `results[].temp_c` | The ambient air temperature measured in degrees Celsius. |
| `results[].wind_speed_kt` | The sustained wind speed measured in knots. |
| `results[].visibility_miles` | The horizontal visibility distance measured in statute miles. |
| `results[].altimeter_hpa` | The atmospheric pressure altimeter setting in hectopascals. |

### Notes

- Accepts a comma-separated list containing between 1 and 20 ICAO station codes.
- The report_type parameter accepts 'metar' for current observations or 'taf' for terminal forecasts.
- Airports lacking an active report are excluded from the results array.
- The response does not support pagination; setting a limit only caps the total returned items.

### Pricing

$0.010188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/airport-weather.json`](../../../catalog/models/natural-hazards/airport-weather.json) · Store page: https://www.sandbase.ai/model/natural-hazards/airport-weather
