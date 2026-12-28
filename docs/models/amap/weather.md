# AMap Weather API: pricing, parameters and code examples

`amap/weather` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Fweather#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Weather for a city or district adcode (from `cities`, `district` or `reverse_geocode`).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fweather#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fweather#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/weather", "adcode": "110000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/weather', {'adcode': '110000'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/weather", {
  "adcode": "110000"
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
	result, err := c.Run(ctx, "amap/weather", sandbase.Params{
		"adcode": "110000",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amap/weather` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `adcode` | string | yes | 6-digit administrative code (adcode), e.g. 110000 Beijing, 110101 Dongcheng. Resolve with `cities` or `district`. Pattern: ^[0-9]{6}$.  |

## Details

The AMap Weather API returns current weather observations and multi-day forecasts for administrative areas in China. It requires a 6-digit administrative division code (adcode) identifying the target city or district. The response includes current temperatures, daily day and night condition summaries, and wind statistics.

### Use cases

- Displaying real-time temperature and condition badges for a selected city in a mobile app.
- Showing multi-day weather outlooks alongside travel planning tools.
- Warning field workers about upcoming high wind or freezing night conditions in specific districts.
- Enhancing route overviews with current weather at the trip destination.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/weather" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"adcode": "110000"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `adcode` | string | Yes | 6-digit administrative code (adcode), e.g. 110000 Beijing, 110101 Dongcheng. Resolve with `cities` or `district`. Pattern: ^[0-9]{6}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "adcode": "110000",
  "forecast": [
    {
      "date": "2026-12-27",
      "day": {
        "max_temp_c": 2,
        "min_temp_c": -6,
        "weather": "晴",
        "weather_code": "00",
        "wind_direction": "西风",
        "wind_direction_code": "6",
        "wind_power": "4-5",
        "wind_power_code": "2"
      },
      "night": {
        "max_temp_c": 2,
        "min_temp_c": -9,
        "weather": "晴",
        "weather_code": "00",
        "wind_direction": "西风",
        "wind_direction_code": "6",
        "wind_power": "4-5",
        "wind_power_code": "2"
      },
      "weekday": 6
    }
  ],
  "live": {
    "temperature_c": -9,
    "weather": "晴",
    "weather_code": "00"
  },
  "observed_at_ms": 1798333246321,
  "report_time": "2026-12-27 08:30:00",
  "source_url": "https://www.amap.com/service/weather?adcode=110000"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `adcode` | The 6-digit administrative area code queried for weather data. |
| `live.temperature_c` | The current observed temperature in degrees Celsius. |
| `live.weather` | The current weather description in Chinese characters, such as 晴 (clear). |
| `live.weather_code` | The numeric condition code identifying the current weather. |
| `forecast[].date` | The forecast date in YYYY-MM-DD format. |
| `forecast[].day.max_temp_c` | The predicted daytime maximum temperature in degrees Celsius. |
| `forecast[].day.min_temp_c` | The predicted daytime minimum temperature in degrees Celsius. |
| `forecast[].day.wind_direction` | The daytime prevailing wind direction in Chinese text. |
| `forecast[].night.weather` | The predicted nighttime weather condition description in Chinese text. |
| `report_time` | The timestamp when the weather report was generated, in YYYY-MM-DD HH:mm:ss format. |

### Notes

- The `adcode` must be a valid 6-digit string matching the pattern `^[0-9]{6}$`.
- Valid adcode identifiers can be retrieved from [amap/cities](/apis/amap/cities) or [amap/district](/apis/amap/district).
- Weather condition and wind direction strings are returned in Chinese text alongside numeric status codes.
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/weather.json`](../../../catalog/models/amap/weather.json) · Store page: https://www.sandbase.ai/model/amap/weather
