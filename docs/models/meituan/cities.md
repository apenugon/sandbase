# Meituan City List API: pricing, parameters and code examples

`meituan/cities` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fcities#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

List all cities available on Meituan along with their IDs, geographic coordinates, pinyin, and operational status. Accepts an optional limit parameter to cap the number of returned records.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fcities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fcities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/cities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/cities", {});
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
	result, err := c.Run(ctx, "meituan/cities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/meituan/cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the full catalog of approximately 1,200 Meituan cities, including platform identifiers, Chinese names, center coordinates, and operational status. It requires no inputs by default and returns the entire directory in one response. Callers can supply an optional limit parameter to restrict the total number of returned entries.

### Use cases

- Resolve city IDs required by downstream endpoints like district areas, food filters, and local attraction lists.
- Verify whether Meituan actively operates services in a given municipality using the operational status flag.
- Obtain central latitude and longitude coordinates for cities across mainland China.
- Populate city selector interfaces using standardized Chinese names and pinyin romanization.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/cities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cities",
  "count": 1212,
  "platform": "meituan",
  "results": [
    {
      "collected_at": "2026-12-27T08:41:45+00:00",
      "division_label": "北京--北京",
      "id": "1",
      "is_open": true,
      "latitude": 39.9049873,
      "longitude": 116.4052887,
      "name": "北京",
      "pinyin": "beijing",
      "platform": "meituan",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of city records returned in the response. |
| `results[].id` | Unique city identifier used as input for other location-dependent Meituan endpoints. |
| `results[].name` | Official Chinese name of the city. |
| `results[].pinyin` | Pinyin spelling of the city name in lowercase Latin characters. |
| `results[].latitude` | Latitude coordinate of the city center. |
| `results[].longitude` | Longitude coordinate of the city center. |
| `results[].is_open` | Boolean indicator showing whether Meituan services operate in this city. |
| `results[].division_label` | Parent administrative hierarchy for the city, present only for certain locations. |
| `results[].rank` | Numeric rank indicating the platform priority or sorting order of the city. |

### Notes

- A single request returns the complete dataset without pagination when the limit parameter is omitted.
- The limit parameter accepts an integer of 1 or greater to restrict the number of entries returned in the results array.
- The division_label field is optional and only appears on specific municipal entries.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/cities.json`](../../../catalog/models/meituan/cities.json) · Store page: https://www.sandbase.ai/model/meituan/cities
