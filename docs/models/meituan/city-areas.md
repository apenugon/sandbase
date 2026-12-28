# Meituan Districts and Business Areas API: pricing, parameters and code examples

`meituan/city-areas` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fcity-areas#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

List administrative districts and commercial business areas for a given Meituan city using its numeric city ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fcity-areas#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meituan%2Fcity-areas#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/city-areas", "city_id": "10"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/city-areas', {'city_id': '10'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meituan/city-areas", {
  "city_id": "10"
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
	result, err := c.Run(ctx, "meituan/city-areas", sandbase.Params{
		"city_id": "10",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/meituan/city-areas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other…  |

## Details

This endpoint returns the complete list of districts and nested commercial business areas for a specified city on Meituan. It requires a numeric city ID parameter and accepts an optional limit to cap the number of returned districts. Each entry includes district metadata alongside associated neighborhood business zone identifiers and names.

### Use cases

- Populate regional and neighborhood filter menus in local directory applications.
- Map platform merchant locations to specific municipal districts and commercial zones.
- Aggregate local store metrics and density by commercial neighborhood.
- Cross-reference business area identifiers found in shop detail listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/city-areas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "10"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Meituan city ID, a digit string such as 1 (Beijing), 10 (Shanghai) or 20 (Guangzhou): the id on cities rows, or on must_eat_cities and must_play_cities rows for the two lists, which also cover overseas cities. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "city_areas",
  "count": 16,
  "platform": "meituan",
  "results": [
    {
      "business_areas": [
        {
          "id": "281",
          "name": "源深体育中心"
        }
      ],
      "city_id": "10",
      "collected_at": "2026-12-27T08:41:45+00:00",
      "id": "5",
      "name": "浦东新区",
      "platform": "meituan",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of district objects returned in the results array. |
| `results[].id` | The unique identifier of the administrative district. |
| `results[].name` | The localized name of the administrative district. |
| `results[].city_id` | The numeric Meituan city identifier associated with the district. |
| `results[].rank` | The platform display sorting order for the district within the city. |
| `results[].collected_at` | The timestamp recording when the platform data was retrieved. |
| `results[].business_areas[].id` | The unique identifier of the business area or neighborhood. |
| `results[].business_areas[].name` | The localized name of the business area or neighborhood. |

### Notes

- The city_id parameter requires a digit string matching an existing Meituan city identifier, such as 1 for Beijing or 10 for Shanghai.
- Querying a non-existent or invalid city ID returns an empty results list.
- The endpoint delivers all results in a single response without pagination; the optional limit parameter caps the returned count without fetching additional records.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/city-areas.json`](../../../catalog/models/meituan/city-areas.json) · Store page: https://www.sandbase.ai/model/meituan/city-areas
