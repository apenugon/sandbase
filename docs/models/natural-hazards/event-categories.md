# Natural Hazards Event Categories API: pricing, parameters and code examples

`natural-hazards/event-categories` · data API · Natural Hazards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/natural-hazards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=natural-hazards%2Fevent-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the classification categories for natural hazards, providing identifiers and definitions for filtering event feeds.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fevent-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=natural-hazards%2Fevent-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "natural-hazards/event-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('natural-hazards/event-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("natural-hazards/event-categories", {});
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
	result, err := c.Run(ctx, "natural-hazards/event-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/natural-hazards/event-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the standardized list of natural hazard event categories along with their identifiers and descriptions. Category identifiers from this list can serve as filter values when querying natural events. The request accepts an optional limit parameter to restrict the count of returned items.

### Use cases

- Retrieve valid category identifiers to filter incident feeds by disaster type.
- Populate category selection menus in risk assessment dashboards.
- Map incoming environmental reports to standard natural hazard classifications.
- Verify category descriptions and metadata for research taxonomy systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/natural-hazards/event-categories" \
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
  "action": "event_categories",
  "count": 13,
  "platform": "natural_hazards",
  "results": [
    {
      "attribution": "Natural event index from NASA EONET (https://eonet.gsfc.nasa.gov); original source links provided per event; not an official NASA product.",
      "category_id": "drought",
      "collected_at": "2026-12-27T14:53:50+00:00",
      "description": "Long lasting absence of precipitation affecting agriculture and livestock, and the overall availability of food and water.",
      "license": "CC0-1.0",
      "platform": "natural_hazards",
      "rank": 1,
      "source": "nasa_eonet",
      "title": "Drought",
      "total_count": 13,
      "url": "https://eonet.gsfc.nasa.gov/api/v3/categories/drought"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category records included in the current response. |
| `results[].category_id` | The unique identifier for the event category, used for filtering natural events. |
| `results[].title` | The human-readable title of the hazard category. |
| `results[].description` | A detailed explanation of the phenomena and conditions included in this category. |
| `results[].rank` | The integer ordering rank assigned to the category. |
| `results[].url` | The external URL link to the official category definition. |

### Notes

- The optional limit parameter restricts the response to at most the specified number of categories.
- Results do not use pagination and return the complete set of categories when limit is omitted.
- Category identifiers from category_id match the expected category input on the natural events endpoint.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/natural-hazards/event-categories.json`](../../../catalog/models/natural-hazards/event-categories.json) · Store page: https://www.sandbase.ai/model/natural-hazards/event-categories
