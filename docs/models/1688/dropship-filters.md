# 1688 Dropshipping Selection Filters API: pricing, parameters and code examples

`1688/dropship-filters` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fdropship-filters#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Lists the available product category hierarchies, range boundaries, sorting options, and tag filters for 1688 dropship and wholesale selections. Requires no input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fdropship-filters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fdropship-filters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/dropship-filters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/dropship-filters', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/dropship-filters", {});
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
	result, err := c.Run(ctx, "1688/dropship-filters", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/dropship-filters` with the body above minus `model`.

## Details

This endpoint returns the complete filtering metadata for 1688 dropshipping and wholesale products, including category trees, sort options, and numeric range boundaries. It accepts an empty request body without requiring parameters. The retrieved IDs and filter keys can be applied directly to downstream dropshipping product search endpoints.

### Use cases

- Populate category navigation menus and subcategory trees for sourcing workflows.
- Map platform tag IDs such as shipping label options into search requests.
- Retrieve valid sort keys to order product search queries.
- Discover valid price and sales volume range limits for product filtering.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/dropship-filters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "dropship_filters",
  "platform": "alibaba1688",
  "results": {
    "categories": [
      {
        "category_id": "130822220",
        "category_name": "个护/家清",
        "children": [
          {
            "category_id": "122196011",
            "category_name": "衣物清洁护理",
            "children": [
              {
                "category_id": "202295005",
                "category_name": "衣物去渍湿巾"
              }
            ]
          }
        ]
      }
    ],
    "collected_at": "2026-12-27T14:45:07+00:00",
    "platform": "1688",
    "range_filters": [
      {
        "label": "代发价格",
        "param_max": "max_price",
        "param_min": "min_price"
      }
    ],
    "sorts": [
      {
        "label": "综合排序",
        "sort": "default"
      }
    ],
    "tag_filters": [
      {
        "filter_id": "industry_offer_tags:441218",
        "group_label": "密文面单",
        "is_exclusive": false,
        "label": "淘宝"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.categories[].category_id` | The unique identifier for a top-level product category. |
| `results.categories[].children[].children[].category_id` | The unique identifier for a leaf product category. |
| `results.range_filters[].param_min` | The parameter name representing the minimum threshold of a numeric range filter. |
| `results.range_filters[].presets[].min` | The lower bound value for a predefined range option. |
| `results.sorts[].sort` | The sorting key value supported by search endpoints. |
| `results.tag_filters[].filter_id` | The specific filter identifier string passed to search queries. |
| `results.tag_filters[].is_exclusive` | Indicates whether the tag filter cannot be combined with other tags. |

### Notes

- This endpoint takes an empty JSON object as its request body and requires no input parameters.
- Categories are arranged hierarchically, and only leaf category IDs should be passed to downstream product queries.
- Tag filter identifiers use a prefixed key-value format such as industry_offer_tags:441218.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/dropship-filters.json`](../../../catalog/models/1688/dropship-filters.json) · Store page: https://www.sandbase.ai/model/1688/dropship-filters
