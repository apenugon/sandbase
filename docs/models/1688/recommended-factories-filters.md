# 1688 Factory Finder Filters and Sorts API: pricing, parameters and code examples

`1688/recommended-factories-filters` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Frecommended-factories-filters#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List available category filters and sort options for 1688 factory search endpoints. Returns filter identifiers, group labels, and sorting codes without requiring any input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Frecommended-factories-filters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Frecommended-factories-filters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/recommended-factories-filters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/recommended-factories-filters', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/recommended-factories-filters", {});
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
	result, err := c.Run(ctx, "1688/recommended-factories-filters", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/recommended-factories-filters` with the body above minus `model`.

## Details

This endpoint returns the complete list of category filters and sort orders supported by 1688 factory searches. It requires no request parameters. The resulting identifiers can be passed directly to factory recommendation and supplier search endpoints.

### Use cases

- Populate category filter selection menus in supplier sourcing dashboards.
- Retrieve valid sort parameters for ranking factory discovery queries.
- Map internal product categories to native 1688 category filter identifiers.
- Validate supported factory discovery criteria before running batch supplier lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/recommended-factories-filters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recommended_factories_filters",
  "platform": "alibaba1688",
  "results": {
    "collected_at": "2026-12-27T14:45:51+00:00",
    "filters": [
      {
        "filter_id": "category:97",
        "group_label": "一级类目",
        "is_exclusive": true,
        "label": "美妆"
      }
    ],
    "platform": "1688",
    "sorts": [
      {
        "label": "综合排序",
        "sort": "default"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the filter retrieval action executed by the platform. |
| `results.collected_at` | Timestamp indicating when the filter and sort options were recorded. |
| `results.filters[].filter_id` | Identifier to pass into factory recommendation search parameters. |
| `results.filters[].group_label` | Classification name of the category group. |
| `results.filters[].is_exclusive` | Boolean flag indicating if only one option from this group can be selected. |
| `results.filters[].label` | Display name of the category filter. |
| `results.sorts[].label` | Display text describing the sort option. |
| `results.sorts[].sort` | Parameter code used to sort factory search results. |

### Notes

- Accepts an empty JSON object as the request payload.
- Filter and sort display labels are provided in Simplified Chinese.
- Filter identifiers use prefixed values such as category IDs to specify search constraints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/recommended-factories-filters.json`](../../../catalog/models/1688/recommended-factories-filters.json) · Store page: https://www.sandbase.ai/model/1688/recommended-factories-filters
