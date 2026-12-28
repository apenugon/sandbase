# Vehicle Data Recalls Search API: pricing, parameters and code examples

`vehicle-data/recalls` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Frecalls#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

Search NHTSA safety recall campaigns for vehicles sold in the United States by make, model, model year, component, or campaign number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Frecalls#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Frecalls#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/recalls"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/recalls', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/recalls", {});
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
	result, err := c.Run(ctx, "vehicle-data/recalls", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/recalls` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string |  | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `model` | string |  | Model name such as F-150 or CAMRY; part of the name works.  |
| `keyword` | string |  | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and…  |
| `component` | string |  | Component words matched against the official component names, such as AIR BAGS, BRAKES, STEERING or ELECTRICAL.  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `campaign_number` | string |  | NHTSA recall number such as 24V514000; the short form 24V514 also works.  |
| `do_not_drive_only` | string |  | true keeps only recalls with a Do Not Drive warning.  |
| `park_outside_only` | string |  | true keeps only recalls with a warning to park outside because of fire risk.  |

## Details

This endpoint provides access to official vehicle safety recalls filed since 2010, ordered newest first with 20 results per page. Queries accept filters for vehicle attributes like make, model, and year, as well as defect components and risk flags. Each result row represents a distinct combination of make, model, and model year affected by a recall campaign.

### Use cases

- Check a specific vehicle model and year for active safety recalls before resale or inspection.
- Identify urgent safety issues by filtering for recalls with Do Not Drive or Park Outside warnings.
- Retrieve official defect descriptions and manufacturer remedies using an NHTSA campaign number.
- Track recall volume and affected vehicle counts across automotive manufacturers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/recalls" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `campaign_number` | string | No | NHTSA recall number such as 24V514000; the short form 24V514 also works. |
| `component` | string | No | Component words matched against the official component names, such as AIR BAGS, BRAKES, STEERING or ELECTRICAL. |
| `do_not_drive_only` | string | No | true keeps only recalls with a Do Not Drive warning. |
| `keyword` | string | No | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and component, investigations the subject, summary and component. |
| `make` | string | No | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes. |
| `model` | string | No | Model name such as F-150 or CAMRY; part of the name works. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `park_outside_only` | string | No | true keeps only recalls with a warning to park outside because of fire risk. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recalls",
  "count": 20,
  "next_page_token": "pt1.dOMmCsLS8G8Zm_MuEW5O8UbEgxGs4dcASJf2yEP629frrnAdlrZf6waFu-EM34psUms84QNaNRdB-GS_QGp-7DjgyWYA3bDu0I5AiCQnf6D3W2ivcm0JnD9mluzfEf5cML_6GDfzK6pBWsUbqiS01nG7C...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
      "campaign_number": "26V836000",
      "collected_at": "2026-12-27T14:59:04+00:00",
      "component": "EQUIPMENT",
      "consequence_summary": "A nylon hose protection sleeve that crosses the insulating section can conduct electricity, increasing the risk of electrical shock and injury.",
      "data_updated_at": "2026-12-26",
      "defect_summary": "Altec Industries, Inc. (Altec) is recalling certain 2018-2026 AN Series Aerial Device and 2020-2022 AA Series Aerial Device vehicles. The nylon hose protecti...",
      "id": "327623",
      "is_do_not_drive": false,
      "is_park_outside": false,
      "license": "US-Public-Domain",
      "make": "ALTEC",
      "manufacturer": "Altec Industries, Inc.",
      "manufacturer_campaign_number": "CSN-3397",
      "model": "AA SERIES AERIAL DEVICE",
      "model_year": 2020,
      "platform": "vehicle_data",
      "potential_affected_count": 176,
      "rank": 1,
      "recall_type": "V",
      "remedy_summary": "Altec will inspect the hose routing and remove any covering that crosses the insulated section, free of charge. Owner notification letters are expected to be...",
      "report_received_at": "2026-12-18",
      "source": "nhtsa_odi",
      "total_count": 250320
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of recall records returned in the current response page. |
| `next_page_token` | The token to supply in the subsequent request to fetch the next page of results. |
| `pagination.has_more` | A boolean indicating whether additional pages of recall records exist. |
| `results[].campaign_number` | The official NHTSA recall identification number. |
| `results[].component` | The vehicle system or equipment part associated with the safety defect. |
| `results[].defect_summary` | A detailed text description of the safety defect and affected vehicle scope. |
| `results[].remedy_summary` | The corrective action the manufacturer plans to provide to resolve the defect. |
| `results[].is_do_not_drive` | Flag indicating whether NHTSA or the manufacturer issued a Do Not Drive warning. |
| `results[].is_park_outside` | Flag indicating whether the recall includes an urgent warning to park outside due to fire risk. |
| `results[].potential_affected_count` | The total estimated number of vehicle units affected across the entire recall campaign. |

### Notes

- Each page returns 20 results; pass next_page_token into page_token with identical search parameters to fetch the next set.
- Model years can be specified as a four-digit integer up to 2035, with recall records extending back to 1960.
- The do_not_drive_only and park_outside_only parameters accept the string 'true' to restrict results to high-severity warnings.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/recalls.json`](../../../catalog/models/vehicle-data/recalls.json) · Store page: https://www.sandbase.ai/model/vehicle-data/recalls
