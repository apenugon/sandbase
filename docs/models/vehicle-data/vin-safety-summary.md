# Vehicle Data Recalls and Safety Summary by VIN API: pricing, parameters and code examples

`vehicle-data/vin-safety-summary` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvin-safety-summary#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Look up recall counts, owner complaints, defect investigations, and crash test ratings for a vehicle make, model, and year using a VIN.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvin-safety-summary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvin-safety-summary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/vin-safety-summary", "vin": "1FTEW1EP5KF"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/vin-safety-summary', {'vin': '1FTEW1EP5KF'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/vin-safety-summary", {
  "vin": "1FTEW1EP5KF"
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
	result, err := c.Run(ctx, "vehicle-data/vin-safety-summary", sandbase.Params{
		"vin": "1FTEW1EP5KF",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/vin-safety-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vin` | string | yes | A Vehicle Identification Number: all 17 characters, or at least the first 11 such as 1FTEW1EP5KF. Letters and digits without I, O or Q, upper or lower case; * may stand for a hidden character. A shorter VIN still gives…  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |

## Details

This endpoint retrieves safety records including recall summaries, consumer complaints, defect investigations, and 5-Star crash ratings for the make, model, and year decoded from a VIN. It accepts a full 17-character VIN or an 11-character partial VIN, along with an optional model year. Returned safety metrics describe the decoded model line rather than verifying individual repair completion on a specific car.

### Use cases

- Evaluating historical recall totals and crash test ratings during used car assessments.
- Displaying defect complaints and safety scores on automotive catalog portals.
- Checking known model-year safety defects before selecting fleet transport assets.
- Screening vehicle records for urgent 'do not drive' or 'park outside' recall alerts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/vin-safety-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vin": "1FTEW1EP5KF"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vin` | string | Yes | A Vehicle Identification Number: all 17 characters, or at least the first 11 such as 1FTEW1EP5KF. Letters and digits without I, O or Q, upper or lower case; * may stand for a hidden character. A shorter VIN still gives the model and equipment. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "vin_safety_summary",
  "platform": "vehicle_data",
  "results": {
    "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
    "body_class": "Pickup",
    "collected_at": "2026-12-27T14:58:57+00:00",
    "complaint_count": 855,
    "complaint_crash_count": 6,
    "complaint_death_total": 0,
    "complaint_fire_count": 6,
    "complaint_injured_total": 12,
    "do_not_drive_recall_count": 0,
    "fuel_type_primary": "Gasoline",
    "investigation_count": 1,
    "license": "US-Public-Domain",
    "make": "FORD",
    "model": "F-150",
    "model_year": 2019,
    "ncap_frontal_stars": 5,
    "ncap_overall_stars": 5,
    "ncap_rollover_stars": 4,
    "ncap_side_stars": 5,
    "open_investigation_count": 0,
    "park_outside_recall_count": 0,
    "platform": "vehicle_data",
    "recall_count": 18,
    "recent_recalls": [
      {
        "campaign_number": "26V373000",
        "component": "EXTERIOR LIGHTING:HEADLIGHTS",
        "is_do_not_drive": false,
        "is_park_outside": false,
        "report_received_at": "2026-06-09"
      }
    ],
    "source": "nhtsa_odi",
    "vin": "1FTEW1EP5KF"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.recall_count` | Total count of safety recalls associated with this make, model, and model year. |
| `results.complaint_count` | Total number of unverified owner complaints on record for this vehicle line. |
| `results.investigation_count` | Total number of defect investigations recorded for this vehicle model year. |
| `results.ncap_overall_stars` | Overall safety star rating achieved in government crash evaluation tests. |
| `results.recent_recalls[].campaign_number` | Official identification code assigned to the safety recall campaign. |
| `results.recent_recalls[].component` | Vehicle part or subsystem identified in the recall notice. |
| `results.recent_recalls[].is_do_not_drive` | Indicates whether the recall contains an urgent advisory to cease driving the vehicle. |
| `results.recent_recalls[].is_park_outside` | Indicates whether the recall directs owners to park outdoors due to a fire hazard. |

### Notes

- The VIN parameter accepts a full 17-character string or a partial prefix of at least 11 characters without letters I, O, or Q.
- The optional model year accepts four-digit integers up to 2035.
- The recent recalls list includes up to five of the latest safety recall campaigns.
- Records reflect make, model, and year safety statistics for vehicles sold in the U.S. and do not indicate whether a specific vehicle has unrepaired recalls.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/vin-safety-summary.json`](../../../catalog/models/vehicle-data/vin-safety-summary.json) · Store page: https://www.sandbase.ai/model/vehicle-data/vin-safety-summary
