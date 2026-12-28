# Vehicle Data Recall Statistics API: pricing, parameters and code examples

`vehicle-data/recall-stats` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Frecall-stats#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get aggregated safety recall statistics grouped by vehicle make, component, or model year for vehicles sold in the United States since 2010.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=100 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Frecall-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Frecall-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/recall-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/recall-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/recall-stats", {});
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
	result, err := c.Run(ctx, "vehicle-data/recall-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/recall-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string |  | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `group_by` | string |  | What to count by: make (default) or component; recall_stats also takes model_year, and complaint_stats takes model.  |
| `min_model_year` | integer |  | Count only vehicles of this model year or later, a four-digit year such as 2015.  |

## Details

This endpoint returns ranked counts of recall campaigns and affected vehicle records since 2010. Queries can aggregate data by vehicle make, component, or model year, and filter by specific manufacturer or minimum model year. Responses also include counts of urgent advisories such as do-not-drive and park-outside orders.

### Use cases

- Identify automotive manufacturers with the highest number of safety recall campaigns.
- Evaluate which vehicle components experience the highest volume of safety defects.
- Count urgent safety warnings like do-not-drive orders across specific car brands.
- Assess historical defect rates by manufacturer prior to acquiring commercial vehicle fleets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/recall-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_by` | string | No | What to count by: make (default) or component; recall_stats also takes model_year, and complaint_stats takes model. |
| `make` | string | No | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes. |
| `min_model_year` | integer | No | Count only vehicles of this model year or later, a four-digit year such as 2015. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recall_stats",
  "count": 100,
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
      "campaign_count": 889,
      "collected_at": "2026-12-27T14:59:09+00:00",
      "data_updated_at": "2026-12-26",
      "do_not_drive_count": 340,
      "group_by": "make",
      "group_key": "FORD",
      "license": "US-Public-Domain",
      "park_outside_count": 8,
      "platform": "vehicle_data",
      "rank": 1,
      "recall_record_count": 11934,
      "source": "nhtsa_odi"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of ranked groups returned in the response array. |
| `results[].rank` | Ranking position of the group based on recall frequency. |
| `results[].group_by` | Dimension used to group the statistics, such as make or component. |
| `results[].group_key` | Identifier or name of the evaluated group, such as the vehicle make name. |
| `results[].campaign_count` | Total number of separate recall campaigns filed for this group. |
| `results[].recall_record_count` | Total number of distinct make, model, and model year records linked to these recalls. |
| `results[].do_not_drive_count` | Number of recall campaigns that include an urgent do-not-drive recommendation. |
| `results[].park_outside_count` | Number of recall campaigns that include a warning instructing owners to park outside. |

### Notes

- The group_by parameter supports make (default), component, and model_year.
- The limit parameter accepts an integer from 1 to 100, defaulting to 100 rows per request.
- The min_model_year parameter requires a four-digit integer, such as 2015, to filter out earlier model years.
- Manufacturer names supplied to the make parameter are case-insensitive.

### Pricing

$0.045 per block of 100 rows: the default 100 rows cost $0.045, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/recall-stats.json`](../../../catalog/models/vehicle-data/recall-stats.json) · Store page: https://www.sandbase.ai/model/vehicle-data/recall-stats
