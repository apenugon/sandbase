# Natural Hazards Japan Weather Warnings API: pricing, parameters and code examples

`natural-hazards/japan-warnings` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-warnings#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up active weather warnings and advisories in force for a specific area of Japan using its six-digit region code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-warnings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-warnings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/japan-warnings", "area_code": "130000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/japan-warnings', {'area_code': '130000'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/japan-warnings", {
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
	result, err := c.Run(ctx, "natural-hazards/japan-warnings", sandbase.Params{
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

Same call via the path form: `POST /v1/api/natural-hazards/japan-warnings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area_code` | string | yes | Six-digit area code such as 130000 for Tokyo, from japan_areas. In japan_forecast, use 014100 for 014030 and 460100 for 460040.  |

## Details

This endpoint provides active meteorological warnings and advisories across municipalities and districts in Japan. Users supply a standard six-digit area code to retrieve current hazard notifications, alert counts, and regional summaries in Japanese. The data reflects current conditions and includes counts of lifted advisories.

### Use cases

- Monitor active weather hazard notifications across specific Japanese administrative districts.
- Display local severe weather advisory alerts on regional travel and municipal dashboards.
- Audit active alert counts against historic thresholds for risk assessment platforms.
- Check for high wind, heavy rain, or storm warnings before scheduling outdoor operations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/japan-warnings" \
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
  "action": "japan_warnings",
  "platform": "natural_hazards",
  "results": {
    "active_warning_count": 25,
    "active_warnings": [
      {
        "area_code": "130020",
        "code": "15",
        "name": "強風注意報",
        "report_type": "VPWW58",
        "status": "継続"
      }
    ],
    "area_code": "130000",
    "attribution": "Source: Japan Meteorological Agency website (https://www.jma.go.jp/). Data processed and formatted by this API.",
    "collected_at": "2026-12-27T14:54:07+00:00",
    "headline": "伊豆諸島北部、伊豆諸島南部では、強風に注意してください。 伊豆諸島北部、伊豆諸島南部、小笠原諸島では、高波に注意してください。 伊豆諸島南部では、急な強い雨や落雷に注意してください。",
    "info_type": "発表",
    "license": "CC-BY-4.0-compatible",
    "lifted_warning_count": 35,
    "office_name": "東京都",
    "office_name_en": "Tokyo",
    "platform": "natural_hazards",
    "publishing_office": "気象庁",
    "report_at": "2026-12-27T12:34:00+00:00",
    "report_count": 6,
    "source": "jma",
    "url": "https://www.jma.go.jp/bosai/warning/#area_type=offices&area_code=130000"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.active_warning_count` | Total number of weather warnings and advisories currently in effect for the region. |
| `results.active_warnings[].area_code` | Identifier code for the specific municipality or local district under the warning. |
| `results.active_warnings[].code` | Numeric classification code corresponding to the specific weather advisory type. |
| `results.active_warnings[].name` | Japanese name of the active warning or advisory, such as strong wind or heavy rain. |
| `results.active_warnings[].status` | Current administrative state of the warning, such as ongoing or continuous. |
| `results.headline` | Summary text in Japanese describing the active conditions and precautions across districts. |
| `results.lifted_warning_count` | Total number of warnings that have been cleared and are no longer in force. |
| `results.office_name_en` | English name of the prefecture or regional administrative office covering the query. |
| `results.report_at` | Timestamp indicating when the meteorological office issued the warning report. |

### Notes

- Requires a valid six-digit area code string, such as 130000 for Tokyo.
- An active_warning_count value of 0 indicates that no warnings or advisories are currently in effect.
- Lifted warnings do not appear in the active_warnings array and are only represented in the lifted_warning_count total.
- Do not use this data for flight planning, navigation, evacuation, or life-safety operations.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/japan-warnings.json`](../../../catalog/models/natural-hazards/japan-warnings.json) · Store page: https://www.sandbase.ai/model/natural-hazards/japan-warnings
