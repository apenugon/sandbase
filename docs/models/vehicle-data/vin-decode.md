# Vehicle Data VIN Decoder API: pricing, parameters and code examples

`vehicle-data/vin-decode` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvin-decode#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Decode a 17-character or partial Vehicle Identification Number into vehicle specifications, including make, model, engine metrics, and factory safety features.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvin-decode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fvin-decode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/vin-decode", "vin": "1FTEW1EP5KF"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/vin-decode', {'vin': '1FTEW1EP5KF'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/vin-decode", {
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
	result, err := c.Run(ctx, "vehicle-data/vin-decode", sandbase.Params{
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

Same call via the path form: `POST /v1/api/vehicle-data/vin-decode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vin` | string | yes | A Vehicle Identification Number: all 17 characters, or at least the first 11 such as 1FTEW1EP5KF. Letters and digits without I, O or Q, upper or lower case; * may stand for a hidden character. A shorter VIN still gives…  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |

## Details

This endpoint decodes a Vehicle Identification Number into technical attributes, factory equipment, and manufacturing details. It accepts a full 17-character VIN or at least the first 11 characters, along with an optional model year. Returned data covers motor vehicles registered or sold in the United States.

### Use cases

- Identify vehicle make, model, and year for automotive inventory cataloging.
- Verify factory driver-assistance and airbag equipment for insurance risk assessments.
- Extract engine displacement, cylinder count, and horsepower for maintenance records.
- Inspect partial VIN entries from vehicle registration cards to resolve body and drivetrain types.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/vin-decode" \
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
  "action": "vin_decode",
  "platform": "vehicle_data",
  "results": {
    "abs": "Standard",
    "airbag_front": "1st Row (Driver and Passenger)",
    "airbag_side": "1st and 2nd Rows",
    "attribution": "Public vehicle information from U.S. DOT NHTSA vPIC API (https://vpic.nhtsa.dot.gov/api/). Covers vehicles registered/sold in the U.S.",
    "body_class": "Pickup",
    "collected_at": "2026-12-27T14:58:40+00:00",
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
    "seats": 6,
    "source": "nhtsa_vpic",
    "transmission_style": "Automatic",
    "vehicle_descriptor": "1FTEW1EP*KF",
    "vehicle_type": "TRUCK",
    "vin": "1FTEW1EP5KF"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.vin` | The Vehicle Identification Number supplied in the request. |
| `results.make` | The commercial brand name of the vehicle. |
| `results.model` | The specific vehicle model name. |
| `results.model_year` | The four-digit production model year. |
| `results.body_class` | The primary vehicle body configuration, such as pickup or sedan. |
| `results.drive_type` | The mechanical configuration of the drivetrain wheels. |
| `results.engine_hp` | The manufacturer brake horsepower rating of the primary engine. |
| `results.plant_city` | The municipality where the manufacturing assembly plant is located. |
| `results.error_code` | Diagnostic code reporting status conditions, such as code 6 for an incomplete VIN input. |

### Notes

- Accepts a full 17-character VIN or partial strings containing at least 11 characters.
- Providing fewer than 17 characters outputs error_code 6 but still returns decoded specifications.
- An unrecognized VIN whose make cannot be determined yields an empty result set.
- Data coverage applies to vehicles registered or sold in the United States.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/vin-decode.json`](../../../catalog/models/vehicle-data/vin-decode.json) · Store page: https://www.sandbase.ai/model/vehicle-data/vin-decode
