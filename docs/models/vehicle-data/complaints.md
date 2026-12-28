# Vehicle Data Owner Safety Complaints API: pricing, parameters and code examples

`vehicle-data/complaints` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fcomplaints#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List vehicle safety complaints filed by owners with NHTSA by make, model, model year, or component.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fcomplaints#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fcomplaints#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/complaints"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/complaints', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/complaints", {});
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
	result, err := c.Run(ctx, "vehicle-data/complaints", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/complaints` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string |  | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `model` | string |  | Model name such as F-150 or CAMRY; part of the name works.  |
| `keyword` | string |  | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and…  |
| `component` | string |  | Component words matched against the official component names, such as AIR BAGS, BRAKES, STEERING or ELECTRICAL.  |
| `fire_only` | string |  | true keeps only complaints in which the owner reported a fire.  |
| `crash_only` | string |  | true keeps only complaints in which the owner reported a crash.  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API returns unverified vehicle safety complaints submitted by vehicle owners, ordered with the newest reports first. Each record includes the vehicle specifications, affected component, incident narrative, state, and reports of crashes, fires, injuries, or deaths. You can filter results by make, model, year, specific component names, or incident attributes such as crashes and fires.

### Use cases

- Monitor emerging component failures reported by drivers for specific vehicle models.
- Filter and audit vehicle safety histories for severe crash or fire incidents.
- Examine owner accounts of electrical or steering defects across commercial fleets.
- Cross-reference customer-reported defects against model year reliability benchmarks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `component` | string | No | Component words matched against the official component names, such as AIR BAGS, BRAKES, STEERING or ELECTRICAL. |
| `crash_only` | string | No | true keeps only complaints in which the owner reported a crash. |
| `fire_only` | string | No | true keeps only complaints in which the owner reported a fire. |
| `keyword` | string | No | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and component, investigations the subject, summary and component. |
| `make` | string | No | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes. |
| `model` | string | No | Model name such as F-150 or CAMRY; part of the name works. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "complaints",
  "count": 20,
  "next_page_token": "pt1.nqTBlQ1L_m58cnp6FC90XZEPowajQgbgzv7IpIvEPqeWw9nxKQyUBTPuka3esFiOL0TyUCVAnsQs_Ro_gHV_5BjlLNmWZUayj6QRMxESfLcRSKDPG_0bZ_1VLOPrpWPMYXykP4jtVz1H0J5nBwyFpDExQ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public safety recall, complaint, and defect investigation data from U.S. DOT NHTSA ODI bulk files (https://static.nhtsa.gov/odi/ffdd/).",
      "collected_at": "2026-12-27T14:59:10+00:00",
      "component": "ELECTRICAL SYSTEM",
      "data_updated_at": "2026-12-26",
      "death_count": 0,
      "id": "2282051",
      "incident_date": "2026-11-23",
      "injured_count": 0,
      "is_crash": false,
      "is_fire": false,
      "license": "US-Public-Domain",
      "make": "RAM",
      "manufacturer": "Chrysler (FCA US, LLC)",
      "model": "PROMASTER",
      "model_year": 2022,
      "odi_number": "11787649",
      "platform": "vehicle_data",
      "rank": 1,
      "received_at": "2026-12-23",
      "source": "nhtsa_odi",
      "state_code": "DE",
      "summary": "This 2022 Ram ProMaster 3500 commercial vehicle experienced two separate in-motion losses of electric power steering assist (steering wheel lockup) that near...",
      "total_count": 229741
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of complaint records returned in the current page. |
| `next_page_token` | Opaque token to pass into page_token to retrieve the subsequent page of complaints. |
| `results[].odi_number` | Unique identification number assigned to the complaint by the Office of Defects Investigation. |
| `results[].make` | Vehicle manufacturer brand name. |
| `results[].model` | Vehicle model name. |
| `results[].model_year` | Four-digit model year of the vehicle. |
| `results[].component` | Vehicle component category identified in the complaint. |
| `results[].summary` | First 1,000 characters of the vehicle owner's description of the issue. |
| `results[].is_crash` | True if the owner reported that a crash occurred as part of the incident. |
| `results[].is_fire` | True if the owner reported that a fire occurred as part of the incident. |

### Notes

- Complaints represent unverified statements from vehicle owners and are not official determinations of a defect.
- Pass next_page_token into the page_token parameter to access the next page of 20 results; the last page omits next_page_token.
- Incident filters crash_only and fire_only accept the string true to restrict results to events with reported collisions or fires.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/complaints.json`](../../../catalog/models/vehicle-data/complaints.json) · Store page: https://www.sandbase.ai/model/vehicle-data/complaints
