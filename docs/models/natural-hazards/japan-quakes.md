# Natural Hazards Japan Earthquake Reports API: pricing, parameters and code examples

`natural-hazards/japan-quakes` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-quakes#inspect)

**Price:** $0.048 per run in this example (actual price may vary) · **Modes:** sync

List recent earthquake reports across Japan with intensity measurements, with options to filter by epicenter keyword and minimum magnitude.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.048 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-quakes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-quakes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/japan-quakes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/japan-quakes', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/japan-quakes", {});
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
	result, err := c.Run(ctx, "natural-hazards/japan-quakes", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/japan-quakes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Epicenter name in Japanese or English, such as Ibaraki. Optional.  |
| `min_magnitude` | string |  | Smallest magnitude, 0 to 10, such as 5. Optional.  |

## Details

This endpoint returns the latest earthquake reports in Japan, detailing magnitude, epicenter locations, and maximum seismic intensity. Requests can filter results using Japanese or English location keywords and a minimum magnitude value. Each record includes a report identifier that links to detailed intensity reports.

### Use cases

- Display recent seismic events on an interactive map of Japan.
- Filter for tremors above a specific magnitude threshold to notify regional monitoring teams.
- Collect report identifiers to retrieve in-depth event data from subsequent endpoints.
- Track historical tremor frequency across specific Japanese prefectures for research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/japan-quakes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Epicenter name in Japanese or English, such as Ibaraki. Optional. |
| `min_magnitude` | string | No | Smallest magnitude, 0 to 10, such as 5. Optional. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "japan_quakes",
  "count": 20,
  "platform": "natural_hazards",
  "results": [
    {
      "attribution": "Source: Japan Meteorological Agency website (https://www.jma.go.jp/). Data processed and formatted by this API.",
      "collected_at": "2026-12-27T14:54:02+00:00",
      "coordinates_code": "+32.6+130.7+0/",
      "epicenter": "熊本県熊本地方",
      "epicenter_en": "Kumamoto Region, Kumamoto Prefecture",
      "event_id": "20261227221335",
      "license": "CC-BY-4.0-compatible",
      "magnitude": 1.9,
      "max_intensity": "1",
      "occurred_at": "2026-12-27T13:13:00+00:00",
      "platform": "natural_hazards",
      "rank": 1,
      "report_at": "2026-12-27T13:20:00+00:00",
      "report_id": "20261227222007_20261227221335_VXSE5k_1.json",
      "source": "jma",
      "title": "震源・震度情報",
      "title_en": "Earthquake and Seismic Intensity Information",
      "total_count": 199
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of earthquake reports returned in the response. |
| `results[].report_id` | Unique identifier for the earthquake report. |
| `results[].event_id` | Identifier assigned to the specific seismic event. |
| `results[].epicenter` | Epicenter location name in Japanese. |
| `results[].epicenter_en` | Epicenter location name in English. |
| `results[].magnitude` | Calculated magnitude value of the earthquake. |
| `results[].max_intensity` | Maximum observed seismic intensity on the Japanese Shindo scale. |
| `results[].occurred_at` | Timestamp indicating when the earthquake occurred. |
| `results[].coordinates_code` | Hypocenter latitude, longitude, and depth encoded as a coordinate string. |

### Notes

- Pagination is not supported; the endpoint returns at most 20 recent records.
- Setting the limit parameter restricts the count of returned items but does not alter available results.
- The keyword parameter accepts epicenter names in either English or Japanese.
- The min_magnitude parameter accepts values between 0 and 10 as strings.

### Pricing

$0.048 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/japan-quakes.json`](../../../catalog/models/natural-hazards/japan-quakes.json) · Store page: https://www.sandbase.ai/model/natural-hazards/japan-quakes
