# Vehicle Data Models by Make API: pricing, parameters and code examples

`vehicle-data/models` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmodels#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List vehicle models associated with a specific manufacturer, with optional filters for model year and vehicle type.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fmodels#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fmodels#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/models", "make": "honda"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/models', {'make': 'honda'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/models", {
  "make": "honda"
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
	result, err := c.Run(ctx, "vehicle-data/models", sandbase.Params{
		"make": "honda",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/models` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string | yes | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `model_year` | integer |  | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings.  |
| `vehicle_type` | string |  | Vehicle type such as car, truck, mpv, motorcycle or bus; part of the name works. vehicle_types lists those of a make.  |

## Details

This endpoint returns vehicle models registered or sold in the United States for a specified manufacturer. Requests require a make name and optionally accept filters for model year, vehicle category, and result count. Responses include standard identification numbers and official names for each model.

### Use cases

- Populate model selection menus after a user chooses a vehicle brand.
- Verify manufacturer model offerings for a specific production year.
- Filter a brand's catalog by vehicle types such as cars, trucks, or motorcycles.
- Map proprietary vehicle records to standard model and make identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/models" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"make": "honda"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `make` | string | Yes | Make name such as toyota, FORD or Harley-Davidson, in upper or lower case. Names come from makes. |
| `model_year` | integer | No | Four-digit model year such as 2019, up to 2035. The earliest is 1960 for recalls, complaints and investigations, 1971 for dimensions, 1980 for decoding and models, and 2010 for safety_ratings. |
| `vehicle_type` | string | No | Vehicle type such as car, truck, mpv, motorcycle or bus; part of the name works. vehicle_types lists those of a make. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "models",
  "count": 362,
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public vehicle information from U.S. DOT NHTSA vPIC API (https://vpic.nhtsa.dot.gov/api/). Covers vehicles registered/sold in the U.S.",
      "collected_at": "2026-12-27T14:58:48+00:00",
      "license": "US-Public-Domain",
      "make_id": "474",
      "make_name": "Honda",
      "model_id": "1861",
      "model_name": "Accord",
      "platform": "vehicle_data",
      "rank": 1,
      "source": "nhtsa_vpic"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of models returned in the response. |
| `results[].make_id` | Unique numeric identifier for the vehicle manufacturer. |
| `results[].make_name` | Official name of the vehicle manufacturer. |
| `results[].model_id` | Unique numeric identifier for the vehicle model. |
| `results[].model_name` | Official name of the vehicle model. |
| `results[].rank` | Position number of the model in the result list. |
| `results[].collected_at` | Timestamp showing when the record was captured. |

### Notes

- The make input accepts names in uppercase, lowercase, or mixed case.
- The model_year parameter accepts four-digit years between 1980 and 2035.
- Setting limit restricts the response to the specified number of records without altering pagination.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/models.json`](../../../catalog/models/vehicle-data/models.json) · Store page: https://www.sandbase.ai/model/vehicle-data/models
