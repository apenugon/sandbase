# Vehicle Data Manufacturer by WMI API: pricing, parameters and code examples

`vehicle-data/wmi-decode` · data API · Vehicle Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vehicle-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fwmi-decode#inspect)

**Price:** $0.003 per run in this example (actual price may vary) · **Modes:** sync

Look up vehicle manufacturer details, vehicle types, and makes matching a World Manufacturer Identifier code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fwmi-decode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vehicle-data%2Fwmi-decode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/wmi-decode", "wmi": "1HG"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vehicle-data/wmi-decode', {'wmi': '1HG'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vehicle-data/wmi-decode", {
  "wmi": "1HG"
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
	result, err := c.Run(ctx, "vehicle-data/wmi-decode", sandbase.Params{
		"wmi": "1HG",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vehicle-data/wmi-decode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `wmi` | string | yes | World Manufacturer Identifier: the first 3 characters of a VIN, such as 1HG, 5YJ or WBA; 6 characters for small makers.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns manufacturer records associated with a specific World Manufacturer Identifier (WMI) code. It provides maker names, official corporate entities, and vehicle classifications for vehicles registered or sold in the U.S. Supply a 3-character WMI code (or 6-character code for low-volume manufacturers) to retrieve matching entries.

### Use cases

- Identify the manufacturer and vehicle type from the initial characters of a VIN.
- Validate that a vehicle make aligns with an assigned WMI during intake.
- Enrich vehicle inventory databases with official manufacturer entity names.
- Standardize vehicle make and common names across automotive registration records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vehicle-data/wmi-decode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"wmi": "1HG"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `wmi` | string | Yes | World Manufacturer Identifier: the first 3 characters of a VIN, such as 1HG, 5YJ or WBA; 6 characters for small makers. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "wmi_decode",
  "count": 1,
  "platform": "vehicle_data",
  "results": [
    {
      "attribution": "Public vehicle information from U.S. DOT NHTSA vPIC API (https://vpic.nhtsa.dot.gov/api/). Covers vehicles registered/sold in the U.S.",
      "collected_at": "2026-12-27T14:58:44+00:00",
      "common_name": "Honda",
      "created_on": "2015-03-26",
      "license": "US-Public-Domain",
      "make": "HONDA",
      "manufacturer_name": "AMERICAN HONDA MOTOR CO., INC.",
      "platform": "vehicle_data",
      "rank": 1,
      "source": "nhtsa_vpic",
      "vehicle_type": "Passenger Car",
      "wmi": "1HG"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of results included in the response. |
| `results[].wmi` | The World Manufacturer Identifier code matched in the query. |
| `results[].manufacturer_name` | The legal name of the manufacturing company. |
| `results[].common_name` | The widely recognized brand or trade name of the manufacturer. |
| `results[].make` | The vehicle make associated with this identifier. |
| `results[].vehicle_type` | The classification of the vehicle, such as Passenger Car. |
| `results[].created_on` | The date when the record was initially logged in the registry. |
| `results[].collected_at` | The timestamp indicating when the dataset entry was retrieved. |

### Notes

- Input codes are typically 3 characters, but small-volume makers use 6 characters.
- Use the limit parameter to restrict the maximum number of items returned in the results list.
- Coverage is focused on vehicles sold or registered within the United States.

### Pricing

$0.003 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vehicle-data/wmi-decode.json`](../../../catalog/models/vehicle-data/wmi-decode.json) · Store page: https://www.sandbase.ai/model/vehicle-data/wmi-decode
