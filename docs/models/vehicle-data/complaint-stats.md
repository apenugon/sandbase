# Vehicle Data Complaint Statistics API: pricing, parameters and code examples

`vehicle-data/complaint-stats` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fcomplaint-stats#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List aggregated safety complaints, crashes, fires, injuries, and fatalities grouped by vehicle make, model, or component.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=100 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fcomplaint-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fcomplaint-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/complaint-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/complaint-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/complaint-stats", {});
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
	result, err := c.Run(ctx, "vehicle-data/complaint-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/complaint-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string |  | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `group_by` | string |  | What to count by: make (default) or component; recall_stats also takes model_year, and complaint_stats takes model.  |
| `min_model_year` | integer |  | Count only vehicles of this model year or later, a four-digit year such as 2015.  |

## Details

Retrieve aggregated owner complaint records filed for vehicles registered in the United States. The endpoint tabulates unverified owner reports along with associated crash, fire, injury, and death counts. Requests accept filters for vehicle make and minimum model year, grouping the top records by make, model, or component.

### Use cases

- Compare reported incident counts across major automobile manufacturers.
- Identify which vehicle components trigger the highest incident and fire reports for a make.
- Rank vehicle models within a brand by injury and crash frequency.
- Review complaint volumes for vehicles manufactured after a specific model year.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/complaint-stats" \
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
  "action": "complaint_stats",
  "count": 100,
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
      "collected_at": "2026-12-27T14:59:09+00:00",
      "complaint_count": 38852,
      "crash_count": 1183,
      "data_updated_at": "2026-12-26",
      "death_total": 26,
      "fire_count": 494,
      "group_by": "make",
      "group_key": "FORD",
      "injured_total": 1188,
      "license": "US-Public-Domain",
      "platform": "vehicle_data",
      "rank": 1,
      "source": "nhtsa_odi"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier of the executed API action. |
| `count` | Number of records returned in the response list. |
| `results[].group_key` | Name of the make, model, or component being aggregated. |
| `results[].group_by` | Aggregation criteria applied to the query. |
| `results[].rank` | Position of the group based on total complaint volume. |
| `results[].complaint_count` | Total count of owner complaints filed for the group. |
| `results[].crash_count` | Total number of vehicle crashes reported within the complaints. |
| `results[].fire_count` | Total number of vehicle fires reported within the complaints. |
| `results[].injured_total` | Total count of injuries reported by vehicle owners. |
| `results[].death_total` | Total count of fatalities reported by vehicle owners. |

### Notes

- Requests return up to 100 rows per query.
- Grouping by model requires supplying a make filter.
- Data reflects raw owner reports and is not adjusted for total vehicle sales volume.

### Pricing

$0.045 per block of 100 rows: the default 100 rows cost $0.045, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/complaint-stats.json`](../../../catalog/models/vehicle-data/complaint-stats.json) · Store page: https://www.sandbase.ai/model/vehicle-data/complaint-stats
