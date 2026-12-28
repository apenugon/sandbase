# Vehicle Data Recall Details API: pricing, parameters and code examples

`vehicle-data/recall-detail` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Frecall-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Look up detailed safety recall records by NHTSA campaign number, including defect descriptions, safety hazards, remedies, and impacted vehicle models.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Frecall-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Frecall-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/recall-detail", "campaign_number": "24V514000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/recall-detail', {'campaign_number': '24V514000'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/recall-detail", {
  "campaign_number": "24V514000"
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
	result, err := c.Run(ctx, "vehicle-data/recall-detail", sandbase.Params{
		"campaign_number": "24V514000",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/recall-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `campaign_number` | string | yes | NHTSA recall number such as 24V514000; the short form 24V514 also works.  |

## Details

This endpoint returns detailed safety recall records for vehicles registered or sold in the United States. Provide an official NHTSA recall campaign number to retrieve defect details, safety consequences, and manufacturer remedy plans. Responses also include estimated affected unit counts and lists of impacted make, model, and year pairings.

### Use cases

- Verify whether a specific fleet vehicle is subject to a known safety recall campaign.
- Display official defect descriptions and repair instructions inside maintenance portals.
- Check whether an active recall contains severe warnings like park outside or do not drive instructions.
- Evaluate total impacted unit volumes across affected makes and model years for safety risk assessments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/recall-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"campaign_number": "24V514000"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `campaign_number` | string | Yes | NHTSA recall number such as 24V514000; the short form 24V514 also works. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recall_detail",
  "platform": "vehicle_data",
  "results": {
    "affected_model_count": 2,
    "affected_vehicles": [
      {
        "make": "GILLIG",
        "model": "LOW FLOOR",
        "model_year": 2023
      }
    ],
    "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
    "campaign_number": "24V514000",
    "collected_at": "2026-12-27T14:59:07+00:00",
    "components": [
      "STEERING:CRITICAL FASTENERS"
    ],
    "consequence_summary": "A loose steering shaft can cause a complete loss of steering control, increasing the risk of a crash.",
    "defect_summary": "Gillig, LLC (Gillig) is recalling certain 2023-2024 Low Floor transit buses.  The steering spline shaft fasteners may have been improperly tightened, allowin...",
    "initiated_by": "MFR",
    "is_do_not_drive": false,
    "is_park_outside": false,
    "license": "US-Public-Domain",
    "manufacturer": "Gillig, LLC",
    "owner_notified_at": "2024-08-13",
    "platform": "vehicle_data",
    "potential_affected_count": 1189,
    "recall_type": "V",
    "remedy_summary": "Gillig will tighten the fasteners, free of charge.  Owner notification letters were mailed August 13, 2024.  Owners may contact Gillig customer service at 1-...",
    "report_received_at": "2024-07-05",
    "source": "nhtsa_odi"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.campaign_number` | The official NHTSA identification number assigned to the recall campaign. |
| `results.manufacturer` | The name of the vehicle or equipment manufacturer responsible for the recall. |
| `results.components[]` | The specific vehicle systems or components involved in the safety defect. |
| `results.defect_summary` | A detailed explanation of the defect or noncompliance issue. |
| `results.consequence_summary` | An explanation of the safety hazards and crash risks caused by the defect. |
| `results.remedy_summary` | The corrective action the manufacturer provides to fix the safety defect. |
| `results.potential_affected_count` | The total estimated number of vehicles or components impacted by the recall. |
| `results.affected_vehicles[].model_year` | The model year of an impacted vehicle combination. |
| `results.is_do_not_drive` | Indicates whether the manufacturer or NHTSA advises owners not to drive the vehicle until repaired. |

### Notes

- The campaign_number input accepts both standard nine-character NHTSA identifiers and six-character short forms.
- The affected_vehicles list returns up to 200 make, model, and model year combinations out of the total count in affected_model_count.
- Data coverage is restricted to vehicles and components registered or sold in the United States.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/recall-detail.json`](../../../catalog/models/vehicle-data/recall-detail.json) · Store page: https://www.sandbase.ai/model/vehicle-data/recall-detail
