# Natural Hazards Japan Quake Intensity by Prefecture API: pricing, parameters and code examples

`natural-hazards/japan-quake-detail` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-quake-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Get seismic intensity levels by prefecture, epicenter details, and tsunami advisories for a specific Japanese earthquake using its report identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-quake-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-quake-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/japan-quake-detail", "report_id": "20261222210434_20261222210148_VXSE5k_1.json"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/japan-quake-detail', {'report_id': '20261222210434_20261222210148_VXSE5k_1.json'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/japan-quake-detail", {
  "report_id": "20261222210434_20261222210148_VXSE5k_1.json"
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
	result, err := c.Run(ctx, "natural-hazards/japan-quake-detail", sandbase.Params{
		"report_id": "20261222210434_20261222210148_VXSE5k_1.json",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/japan-quake-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `report_id` | string | yes | Report identifier ending in .json, the report_id on japan_quakes rows. An unknown report returns an empty result.  |

## Details

This API retrieves detailed seismic observations for an individual earthquake event in Japan. It returns the epicenter location, magnitude, overall maximum intensity, tsunami commentary, and maximum intensity values for each affected prefecture. A report identifier ending in .json is required to fetch the data.

### Use cases

- Map regional shaking severity across Japanese prefectures following an earthquake.
- Check official tsunami advisory comments associated with a specific seismic event.
- Archive historical seismic intensity records and epicenter locations for geological research.
- Evaluate potential infrastructure disruption by checking prefecture-level ground motion ratings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/japan-quake-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"report_id": "20261222210434_20261222210148_VXSE5k_1.json"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `report_id` | string | Yes | Report identifier ending in .json, the report_id on japan_quakes rows. An unknown report returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "japan_quake_detail",
  "platform": "natural_hazards",
  "results": {
    "attribution": "Source: Japan Meteorological Agency website (https://www.jma.go.jp/). Data processed and formatted by this API.",
    "collected_at": "2026-12-27T14:54:05+00:00",
    "epicenter": "茨城県南部",
    "forecast_comment": "この地震による津波の心配はありません。",
    "headline": "２２日２１時０１分ころ、地震がありました。",
    "license": "CC-BY-4.0-compatible",
    "magnitude": 3.3,
    "max_intensity": "1",
    "occurred_at": "2026-12-22T12:01:00+00:00",
    "platform": "natural_hazards",
    "prefecture_intensities": [
      {
        "code": "08",
        "max_intensity": "1",
        "name": "茨城県"
      }
    ],
    "publishing_office": "気象庁",
    "report_at": "2026-12-22T12:04:00+00:00",
    "report_id": "20261222210434_20261222210148_VXSE5k_1.json",
    "source": "jma",
    "title": "震源・震度情報",
    "url": "https://www.jma.go.jp/bosai/map.html#contents=earthquake_map"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.epicenter` | Name of the earthquake epicenter location in Japanese. |
| `results.magnitude` | Reported magnitude value of the seismic event. |
| `results.max_intensity` | Highest overall seismic intensity recorded across all locations. |
| `results.occurred_at` | Timestamp indicating when the earthquake occurred in UTC. |
| `results.forecast_comment` | Official advisory statement regarding potential tsunami danger. |
| `results.prefecture_intensities[].code` | Standard two-digit administrative code for the prefecture. |
| `results.prefecture_intensities[].name` | Name of the prefecture in Japanese. |
| `results.prefecture_intensities[].max_intensity` | Maximum seismic intensity observed within the specified prefecture. |
| `results.report_id` | Unique identifier string for the earthquake report ending in .json. |

### Notes

- The report_id parameter must be a string ending in .json matching an entry from earthquake listing records.
- An unrecognized or invalid report_id returns an empty result object.
- Data is provided for informational reference rather than real-time evacuation or safety decisions.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/japan-quake-detail.json`](../../../catalog/models/natural-hazards/japan-quake-detail.json) · Store page: https://www.sandbase.ai/model/natural-hazards/japan-quake-detail
