# Natural Hazards Japan Weather Forecast API: pricing, parameters and code examples

`natural-hazards/japan-forecast` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-forecast#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Retrieve three-day weather, wind, and wave forecasts in Japanese for specific regions across Japan using a six-digit regional code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-forecast#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-forecast#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/japan-forecast", "area_code": "130000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/japan-forecast', {'area_code': '130000'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/japan-forecast", {
  "area_code": "130000"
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
	result, err := c.Run(ctx, "natural-hazards/japan-forecast", sandbase.Params{
		"area_code": "130000",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/japan-forecast` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area_code` | string | yes | Six-digit area code such as 130000 for Tokyo, from japan_areas. In japan_forecast, use 014100 for 014030 and 460100 for 460040.  |

## Details

This endpoint provides regional meteorological forecasts across Japan, covering weather conditions, wind patterns, and wave heights over a three-day period. It accepts a six-digit area code representing an administrative region or prefecture. The response groups forecasts by sub-area with timestamped textual details in Japanese.

### Use cases

- Display three-day local weather summaries on travel itinerary dashboards for Japan.
- Monitor coastal wave height predictions across regional maritime areas.
- Track expected wind pattern changes for outdoor operations and scheduling.
- Integrate localized Japanese weather descriptions into regional logistics tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/japan-forecast" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"area_code": "130000"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area_code` | string | Yes | Six-digit area code such as 130000 for Tokyo, from japan_areas. In japan_forecast, use 014100 for 014030 and 460100 for 460040. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "japan_forecast",
  "platform": "natural_hazards",
  "results": {
    "area_code": "130000",
    "areas": [
      {
        "area_code": "130010",
        "area_name": "東京地方",
        "times": [
          "2026-12-27T17:00:00+09:00"
        ],
        "waves": [
          "０．５メートル"
        ],
        "weathers": [
          "晴れ"
        ],
        "winds": [
          "南西の風　後　北西の風"
        ]
      }
    ],
    "attribution": "Source: Japan Meteorological Agency website (https://www.jma.go.jp/). Data processed and formatted by this API.",
    "collected_at": "2026-12-27T14:54:04+00:00",
    "license": "CC-BY-4.0-compatible",
    "office_name": "東京都",
    "office_name_en": "Tokyo",
    "platform": "natural_hazards",
    "publishing_office": "気象庁",
    "report_at": "2026-12-27T08:00:00+00:00",
    "source": "jma",
    "url": "https://www.jma.go.jp/bosai/forecast/#area_type=offices&area_code=130000"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.area_code` | The requested primary six-digit regional code. |
| `results.office_name_en` | The English name of the regional prefecture or administrative office. |
| `results.report_at` | The UTC timestamp when the forecast report was issued. |
| `results.areas[].area_name` | The Japanese name of the sub-regional forecast area. |
| `results.areas[].times[]` | The timestamp corresponding to each forecast period. |
| `results.areas[].weathers[]` | The predicted weather conditions in Japanese for the matching period. |
| `results.areas[].winds[]` | The expected wind direction and strength in Japanese for the matching period. |
| `results.areas[].waves[]` | The forecasted sea wave heights in Japanese for the matching period. |

### Notes

- Requires a six-digit area code string, such as 130000 for Tokyo.
- Use substitute code 014100 instead of 014030, and 460100 instead of 460040.
- Forecast entries for weather, wind, and waves are supplied as Japanese text.
- This data is for informational purposes and is not intended for navigation, flight planning, or evacuation decisions.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/japan-forecast.json`](../../../catalog/models/natural-hazards/japan-forecast.json) · Store page: https://www.sandbase.ai/model/natural-hazards/japan-forecast
