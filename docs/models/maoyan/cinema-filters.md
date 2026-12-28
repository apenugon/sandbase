# Maoyan Cinema Filters API: pricing, parameters and code examples

`maoyan/cinema-filters` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fcinema-filters#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve cinema filter options for a specified city, including brands, administrative districts, subway stations, hall formats, and theater amenities.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcinema-filters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcinema-filters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/cinema-filters", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/cinema-filters', {'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/cinema-filters", {
  "city_id": "1"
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
	result, err := c.Run(ctx, "maoyan/cinema-filters", sandbase.Params{
		"city_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/cinema-filters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |

## Details

This endpoint provides navigation filter attributes for a designated city. The response groups options by theater chains, districts, metro lines, auditorium types, and customer services, along with matching cinema counts where available. Queries require a numeric Maoyan city identifier.

### Use cases

- Populate location and chain selection menus in movie discovery interfaces.
- Inspect theater availability across specific subway lines and transit stops.
- Analyze the geographic concentration of cinemas across municipal districts and shopping areas.
- Discover filter IDs for screening formats like IMAX and Dolby Atmos to apply in theater searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/cinema-filters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cinema_filters",
  "platform": "maoyan",
  "results": {
    "brands": [
      {
        "cinema_count": 18,
        "id": "188982",
        "name": "万达影城"
      }
    ],
    "cinema_count": 323,
    "city_id": "1",
    "city_name": "北京",
    "collected_at": "2026-12-27T08:41:08+00:00",
    "districts": [
      {
        "areas": [
          {
            "cinema_count": 10,
            "id": "673",
            "name": "望京"
          }
        ],
        "cinema_count": 83,
        "id": "14",
        "name": "朝阳区"
      }
    ],
    "hall_types": [
      {
        "id": "2",
        "name": "IMAX厅"
      }
    ],
    "platform": "maoyan",
    "services": [
      {
        "cinema_count": 291,
        "id": "3",
        "name": "可改签"
      }
    ],
    "subway_lines": [
      {
        "cinema_count": 49,
        "id": "342",
        "name": "1号线八通线",
        "stations": [
          {
            "cinema_count": 4,
            "id": "8391",
            "name": "东单"
          }
        ]
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.cinema_count` | Total count of indexed cinemas operating across the selected city. |
| `results.brands[].name` | Display name of the cinema brand or theater chain. |
| `results.districts[].cinema_count` | Number of cinemas located within the administrative district. |
| `results.districts[].areas[].id` | Identifier for the commercial zone or neighborhood within a district. |
| `results.subway_lines[].stations[].name` | Name of the metro station situated near indexed cinemas. |
| `results.hall_types[].name` | Name of the projection format or auditorium configuration. |
| `results.services[].cinema_count` | Total number of cinemas supporting the specified customer service option. |

### Notes

- The city_id parameter expects a string containing digits representing a Maoyan city ID, such as "1" for Beijing.
- The subway_lines array returns empty for cities that do not operate an underground transit system.
- Items inside hall_types provide identifiers and labels but do not include cinema counts.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/cinema-filters.json`](../../../catalog/models/maoyan/cinema-filters.json) · Store page: https://www.sandbase.ai/model/maoyan/cinema-filters
