# Vehicle Data Defect Investigations API: pricing, parameters and code examples

`vehicle-data/investigations` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Finvestigations#inspect)

**Price:** $0.072 per run in this example (actual price may vary) · **Modes:** sync

List and search NHTSA vehicle defect investigations by investigation number, make, model, model year, or keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.072 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.072)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Finvestigations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Finvestigations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/investigations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/investigations', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/investigations", {});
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
	result, err := c.Run(ctx, "vehicle-data/investigations", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/investigations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string |  | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `model` | string |  | Model name such as F-150 or CAMRY; part of the name works.  |
| `keyword` | string |  | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and…  |
| `open_only` | string |  | true keeps only investigations without a closing date.  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `action_number` | string |  | NHTSA investigation number such as PE24001 or EA22002.  |

## Details

This endpoint returns U.S. defect investigation records sorted newest first, with 20 items per page. Each entry provides details for a specific make, model, model year, and component combination, including subject summaries and open status. Queries can filter by action number, make, model, model year, keyword, or open status.

### Use cases

- Track active regulatory investigations on specific vehicle models or equipment.
- Monitor component failures across model years for fleet risk management.
- Verify whether a specific investigation number has closed or remains under review.
- Cross-reference customer vehicle complaints against formal federal inquiry files.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/investigations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `action_number` | string | No | NHTSA investigation number such as PE24001 or EA22002. |
| `keyword` | string | No | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and component, investigations the subject, summary and component. |
| `make` | string | No | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes. |
| `model` | string | No | Model name such as F-150 or CAMRY; part of the name works. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |
| `open_only` | string | No | true keeps only investigations without a closing date. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "investigations",
  "count": 20,
  "next_page_token": "pt1.9XRVuTPju7Yme9hyEeMhQzpUF1w-DHmCyWAiFzK4Lp8GosU7q8c3UDI2ipyR7INWjPQhFZOp6IyE_bhX5rJMP1duSAyUxnaAEeoS50m0pHvbSHf9gm7ISljtgtoOUWkrasls_-gM9yxyjUk8idnqugaYW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vehicle_data",
  "results": [
    {
      "action_number": "DP26017",
      "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
      "collected_at": "2026-12-27T14:59:12+00:00",
      "component": "POWER TRAIN:AUTOMATIC TRANSMISSION",
      "data_updated_at": "2026-12-27",
      "is_open": true,
      "license": "US-Public-Domain",
      "make": "KIA",
      "manufacturer": "Kia America, Inc.",
      "model": "SELTOS",
      "model_year": 2021,
      "opened_at": "2026-12-22",
      "platform": "vehicle_data",
      "rank": 1,
      "source": "nhtsa_odi",
      "subject": "Intelligent Variable Transmission (IVT) Failure",
      "summary": "The Office of Defects Investigation (ODI) received a petition on October 19, 2026, requesting a defect investigation into potential Intelligent Variable Tran...",
      "total_count": 154521
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination string to supply in the subsequent query for the next page of records. |
| `results[].action_number` | The official NHTSA investigation identifier, such as DP26017. |
| `results[].component` | The automotive system, equipment, or component under inquiry. |
| `results[].is_open` | Indicates true if the investigation has no recorded closing date. |
| `results[].make` | The make or brand name of the vehicle or equipment. |
| `results[].model` | The model name of the vehicle or equipment. |
| `results[].model_year` | The four-digit model year examined in the inquiry. |
| `results[].opened_at` | The date when the agency opened the investigation. |
| `results[].subject` | A brief title describing the alleged defect or compliance issue. |
| `results[].summary` | The narrative overview describing the background, issue, and scope of the investigation. |

### Notes

- Each page outputs up to 20 records; pass next_page_token into page_token to fetch subsequent pages.
- Setting open_only to true restricts results to investigations without a recorded closing date.
- An investigation indicates an inquiry into a potential safety issue and is not a formal finding of a defect.

### Pricing

$0.072 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/investigations.json`](../../../catalog/models/vehicle-data/investigations.json) · Store page: https://www.sandbase.ai/model/vehicle-data/investigations
