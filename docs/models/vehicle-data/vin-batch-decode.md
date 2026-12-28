# Vehicle Data Batch VIN Decoder API: pricing, parameters and code examples

`vehicle-data/vin-batch-decode` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvin-batch-decode#inspect)

**Price:** $0.018584 per run in this example (actual price may vary) · **Modes:** sync

Decode up to 25 vehicle identification numbers simultaneously to retrieve technical specifications, safety equipment, and manufacturing details. Accepts an array or comma-separated list of VINs with an optional model year filter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvin-batch-decode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvin-batch-decode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/vin-batch-decode", "vins": ["1FTEW1EP5KF", "5YJ3E1EA7KF"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/vin-batch-decode', {'vins': ['1FTEW1EP5KF', '5YJ3E1EA7KF']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/vin-batch-decode", {
  "vins": [
    "1FTEW1EP5KF",
    "5YJ3E1EA7KF"
  ]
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
	result, err := c.Run(ctx, "vehicle-data/vin-batch-decode", sandbase.Params{
		"vins": []any{"1FTEW1EP5KF", "5YJ3E1EA7KF"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/vin-batch-decode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vins` | array | yes | 1 to 25 VINs to decode together, as an array or a comma-separated string, each written as in vin. One badly written VIN rejects the whole call before any charge.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |

## Details

This endpoint decodes 1 to 25 vehicle identification numbers in a single request. It returns structured vehicle records including make, model, body style, powertrain, and safety systems for vehicles registered or sold in the United States. Queries accept an array or comma-separated string of VINs alongside optional model year and result limit parameters.

### Use cases

- Populate fleet inventory tables with standardized vehicle specifications.
- Verify vehicle make, model, and plant location during automotive intake processing.
- Inspect factory safety equipment and driver assistance options across multiple trade-in vehicles.
- Categorize vehicle lists by body class, gross vehicle weight rating, and primary fuel type.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/vin-batch-decode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vins": ["1FTEW1EP5KF", "5YJ3E1EA7KF"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vins` | array<string> | Yes | 1 to 25 VINs to decode together, as an array or a comma-separated string, each written as in vin. One badly written VIN rejects the whole call before any charge. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "vin_batch_decode",
  "count": 2,
  "platform": "vehicle_data",
  "results": [
    {
      "abs": "Standard",
      "airbag_front": "1st Row (Driver and Passenger)",
      "airbag_side": "1st and 2nd Rows",
      "attribution": "Public vehicle information from U.S. DOT NHTSA vPIC API (https://vpic.nhtsa.dot.gov/api/). Covers vehicles registered/sold in the U.S.",
      "body_class": "Pickup",
      "collected_at": "2026-12-27T14:58:43+00:00",
      "displacement_l": 2.7,
      "drive_type": "4WD/4-Wheel Drive/4x4",
      "engine_cylinders": 6,
      "engine_hp": 325,
      "error_code": "6",
      "error_label": "6 - Incomplete VIN",
      "esc": "Standard",
      "forward_collision_warning": "Standard",
      "fuel_type_primary": "Gasoline",
      "gvwr": "Class 2E: 6,001 - 7,000 lb (2,722 - 3,175 kg)",
      "lane_departure_warning": "Optional",
      "lane_keep_system": "Optional",
      "license": "US-Public-Domain",
      "make": "FORD",
      "make_id": "460",
      "manufacturer": "FORD MOTOR COMPANY",
      "manufacturer_id": "976",
      "model": "F-150",
      "model_id": "1801",
      "model_year": 2019,
      "pedestrian_aeb": "Standard",
      "plant_city": "DEARBORN",
      "plant_country": "UNITED STATES (USA)",
      "plant_state": "MICHIGAN",
      "platform": "vehicle_data",
      "rank": 1,
      "seats": 6,
      "source": "nhtsa_vpic",
      "transmission_style": "Automatic",
      "vehicle_descriptor": "1FTEW1EP*KF",
      "vehicle_type": "TRUCK",
      "vin": "1FTEW1EP5KF"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of decoded VIN records included in the response. |
| `results[].vin` | The vehicle identification number submitted for decoding. |
| `results[].make` | The commercial brand or marque name of the vehicle. |
| `results[].model` | The specific vehicle model designation. |
| `results[].model_year` | The four-digit production model year assigned to the vehicle. |
| `results[].body_class` | The structural classification of the vehicle body, such as pickup or sedan. |
| `results[].vehicle_type` | The general vehicular category, such as passenger car or truck. |
| `results[].fuel_type_primary` | The primary propulsion fuel utilized by the vehicle engine or motor. |
| `results[].error_label` | A descriptive message detailing decoding issues, such as an incomplete or invalid VIN. |

### Notes

- Input up to 25 VINs as an array of strings or as a single comma-separated text string.
- Any malformed VIN in the input causes the entire query to fail prior to processing.
- Unresolvable VINs return a record containing an error_label and error_code without make or model details.
- The limit parameter accepts an integer greater than or equal to 1 to restrict the maximum number of returned records.

### Pricing

$0.018584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/vin-batch-decode.json`](../../../catalog/models/vehicle-data/vin-batch-decode.json) · Store page: https://www.sandbase.ai/model/vehicle-data/vin-batch-decode
