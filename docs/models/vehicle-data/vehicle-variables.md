# Vehicle Data Attribute Dictionary API: pricing, parameters and code examples

`vehicle-data/vehicle-variables` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvehicle-variables#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List vehicle specification attributes defined in the NHTSA dataset with optional filtering by group or keyword.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=200 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 200) * 1.0)) / 200.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvehicle-variables#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvehicle-variables#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/vehicle-variables"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/vehicle-variables', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/vehicle-variables", {});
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
	result, err := c.Run(ctx, "vehicle-data/vehicle-variables", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/vehicle-variables` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `group` | string |  | Attribute group words such as Mechanical, Active Safety or Exterior.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 200). Billed per block of 200 rows. default `200`; range 1–200 |
| `keyword` | string |  | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and…  |

## Details

This endpoint returns the dictionary of vehicle specification attributes and their metadata. Users can query definitions, expected data types, and system categories across all 145 attributes. Filter results by passing an attribute group name or a search keyword.

### Use cases

- Map decoding attributes to internal inventory databases when ingesting vehicle specification feeds.
- Search for battery and powertrain variables to evaluate electric vehicle technical parameters.
- Filter attributes by group name to build categorized vehicle specification forms.
- Identify expected data types for specific fields prior to parsing vehicle decoding outputs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/vehicle-variables" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group` | string | No | Attribute group words such as Mechanical, Active Safety or Exterior. |
| `keyword` | string | No | Search words, up to 100 characters. makes matches part of the make name, vehicle_variables the attribute's name, group and description, recalls the defect, component and remedy, complaints the owner's account and component, investigations the subject, summary and component. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 200). Billed per block of 200 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "vehicle_variables",
  "count": 145,
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public vehicle information from U.S. DOT NHTSA vPIC API (https://vpic.nhtsa.dot.gov/api/). Covers vehicles registered/sold in the U.S.",
      "collected_at": "2026-12-27T14:59:00+00:00",
      "data_type": "string",
      "description": "This field stores any other battery information that does not belong to any of the other battery related fields.",
      "group_name": "Mechanical/Battery",
      "license": "US-Public-Domain",
      "name": "Other Battery Info",
      "platform": "vehicle_data",
      "rank": 1,
      "source": "nhtsa_vpic",
      "variable_id": "1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of attributes returned in the response. |
| `results[].variable_id` | Unique numeric identifier assigned to the attribute. |
| `results[].name` | Official name of the vehicle specification attribute. |
| `results[].group_name` | Category or vehicle subsystem grouping for the attribute. |
| `results[].data_type` | Expected data format for the field, such as string or lookup. |
| `results[].description` | Explanation of what the attribute measures or records. |
| `results[].rank` | Display order index for the attribute in the dictionary. |

### Notes

- The limit parameter accepts an integer between 1 and 200, defaulting to 200.
- The keyword parameter supports search terms up to 100 characters in length.
- All request parameters are optional; an empty body returns the full dictionary.

### Pricing

$0.0045 per block of 200 rows: the default 200 rows cost $0.0045, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/vehicle-variables.json`](../../../catalog/models/vehicle-data/vehicle-variables.json) · Store page: https://www.sandbase.ai/model/vehicle-data/vehicle-variables
