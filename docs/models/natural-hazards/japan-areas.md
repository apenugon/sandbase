# Natural Hazards Japan Forecast Areas API: pricing, parameters and code examples

`natural-hazards/japan-areas` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fjapan-areas#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List meteorological forecast areas across Japan along with their standard regional area codes. Filter entries by Japanese or English names or retrieve every area code in a single request.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-areas#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fjapan-areas#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/japan-areas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/japan-areas', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/japan-areas", {});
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
	result, err := c.Run(ctx, "natural-hazards/japan-areas", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/japan-areas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Area code or name in Japanese or English, such as tokyo; every area when left out.  |

## Details

This endpoint returns forecast region records for Japan, including Japanese and English names, overseeing meteorological offices, and related parent and child codes. It accepts an optional keyword to filter by name or code and an optional limit parameter to cap the result count. Omission of input parameters retrieves all available forecast areas.

### Use cases

- Look up regional area codes needed as inputs for Japan weather forecast and warning endpoints.
- Map English and Japanese region names to official meteorological area identifiers.
- Inspect hierarchical relationships between parent districts and subordinate child forecast regions.
- Populate location selection menus in regional disaster monitoring interfaces.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/japan-areas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Area code or name in Japanese or English, such as tokyo; every area when left out. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "japan_areas",
  "count": 58,
  "platform": "natural_hazards",
  "results": [
    {
      "area_code": "011000",
      "attribution": "Source: Japan Meteorological Agency website (https://www.jma.go.jp/). Data processed and formatted by this API.",
      "children_codes": [
        "011000"
      ],
      "collected_at": "2026-12-27T14:54:04+00:00",
      "license": "CC-BY-4.0-compatible",
      "name": "宗谷地方",
      "name_en": "Soya",
      "office_name": "稚内地方気象台",
      "parent_code": "010100",
      "platform": "natural_hazards",
      "rank": 1,
      "source": "jma",
      "total_count": 58
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of area records returned in the response. |
| `results[].area_code` | Unique identification code for the forecast area. |
| `results[].name` | Name of the forecast area in Japanese. |
| `results[].name_en` | Name of the forecast area in English. |
| `results[].office_name` | Local meteorological observatory responsible for the area. |
| `results[].parent_code` | Identification code of the parent administrative weather region. |
| `results[].children_codes[]` | Identification codes of subordinate sub-areas within the region. |
| `results[].total_count` | Total number of available area entries matching the query. |

### Notes

- Omit the keyword parameter to return all forecast areas.
- The limit parameter accepts an integer greater than or equal to 1 to cap the returned list size.
- Results do not use page-based navigation.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/japan-areas.json`](../../../catalog/models/natural-hazards/japan-areas.json) · Store page: https://www.sandbase.ai/model/natural-hazards/japan-areas
