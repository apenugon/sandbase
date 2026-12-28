# Vehicle Data Manufacturer WMIs API: pricing, parameters and code examples

`vehicle-data/manufacturer-wmis` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmanufacturer-wmis#inspect)

**Price:** $0.003 per run in this example (actual price may vary) · **Modes:** sync

List World Manufacturer Identifiers (WMIs) assigned to an automaker using a manufacturer name or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fmanufacturer-wmis#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fmanufacturer-wmis#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/manufacturer-wmis", "manufacturer": "987"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/manufacturer-wmis', {'manufacturer': '987'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/manufacturer-wmis", {
  "manufacturer": "987"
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
	result, err := c.Run(ctx, "vehicle-data/manufacturer-wmis", sandbase.Params{
		"manufacturer": "987",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/manufacturer-wmis` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `manufacturer` | string | yes | Manufacturer name such as tesla, or its ID such as 955 (the manufacturer_id in decoded VINs and manufacturers). A name can match several companies; the ID is exact.  |
| `vehicle_type` | string |  | Vehicle type such as car, truck, mpv, motorcycle or bus; part of the name works. vehicle_types lists those of a make.  |

## Details

This endpoint returns the World Manufacturer Identifiers registered to a specific vehicle maker. You provide a manufacturer name or numeric ID, with optional filters for vehicle category and record limits. Each entry includes the three-character WMI code, associated vehicle type, and registration dates.

### Use cases

- Identify all WMI prefixes assigned to an automaker when decoding vehicle identification numbers.
- Filter an automaker's assigned WMI codes by specific vehicle categories like passenger cars or multipurpose vehicles.
- Verify company ownership and official registration dates for specific three-character VIN prefixes.
- Map global manufacturing entities to their regional plant and vehicle type designations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/manufacturer-wmis" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"manufacturer": "987"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `manufacturer` | string | Yes | Manufacturer name such as tesla, or its ID such as 955 (the manufacturer_id in decoded VINs and manufacturers). A name can match several companies; the ID is exact. |
| `vehicle_type` | string | No | Vehicle type such as car, truck, mpv, motorcycle or bus; part of the name works. vehicle_types lists those of a make. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "manufacturer_wmis",
  "count": 7,
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public vehicle information from U.S. DOT NHTSA vPIC API (https://vpic.nhtsa.dot.gov/api/). Covers vehicles registered/sold in the U.S.",
      "collected_at": "2026-12-27T14:58:59+00:00",
      "created_on": "2015-03-26",
      "license": "US-Public-Domain",
      "manufacturer_id": "987",
      "manufacturer_name": "HONDA MOTOR CO., LTD.",
      "platform": "vehicle_data",
      "public_available_date": "2015-01-01",
      "rank": 1,
      "source": "nhtsa_vpic",
      "updated_on": "2015-06-04",
      "vehicle_type": "Passenger Car",
      "wmi": "JHM"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of results returned in the response. |
| `results[].manufacturer_id` | The unique numerical identifier assigned to the vehicle manufacturer. |
| `results[].manufacturer_name` | The official legal name of the vehicle manufacturer. |
| `results[].wmi` | The three-character World Manufacturer Identifier code. |
| `results[].vehicle_type` | The category of vehicle tied to this identifier, such as Passenger Car or Multipurpose Passenger Vehicle. |
| `results[].public_available_date` | The date the identifier assignment became publicly accessible. |
| `results[].created_on` | The date the record was first added to the registry. |
| `results[].updated_on` | The date the record was most recently revised, if applicable. |

### Notes

- Inputting a numeric manufacturer ID yields an exact match, whereas a text name matches any company containing that string.
- The vehicle_type parameter accepts partial string matches such as car, truck, mpv, motorcycle, or bus.
- The limit parameter caps the number of returned records up to a maximum of 200 items per call.

### Pricing

$0.003 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/manufacturer-wmis.json`](../../../catalog/models/vehicle-data/manufacturer-wmis.json) · Store page: https://www.sandbase.ai/model/vehicle-data/manufacturer-wmis
