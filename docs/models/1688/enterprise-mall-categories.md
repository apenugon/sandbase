# 1688 Enterprise Mall Categories API: pricing, parameters and code examples

`1688/enterprise-mall-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fenterprise-mall-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the full category tree for the 1688 enterprise procurement mall in a single call. An optional limit parameter can restrict the maximum number of rows returned.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fenterprise-mall-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fenterprise-mall-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/enterprise-mall-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/enterprise-mall-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/enterprise-mall-categories", {});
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
	result, err := c.Run(ctx, "1688/enterprise-mall-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/enterprise-mall-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint returns the complete category hierarchy from the 1688 enterprise procurement mall. Each record indicates its hierarchical level, name, rank, and parent category when applicable. It requires no inputs by default, but accepts an optional limit parameter to cap the output size.

### Use cases

- Map 1688 enterprise procurement categories into an internal wholesale catalog.
- Build category navigation trees and filter dropdowns for enterprise sourcing tools.
- Track hierarchy changes across commercial goods and industrial supply categories.
- Classify supplier product data against standard 1688 procurement category names.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/enterprise-mall-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "enterprise_mall_categories",
  "count": 173,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:11+00:00",
      "level": 1,
      "name": "日用百货",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed API operation. |
| `count` | The total number of category rows returned. |
| `platform` | The platform identifier associated with the request. |
| `results[]` | List of category entries across all hierarchy levels. |
| `results[].collected_at` | The timestamp indicating when the category record was retrieved. |
| `results[].level` | The hierarchy depth, where 1 indicates a top-level category and 2 indicates a subcategory. |
| `results[].name` | The category title in Chinese. |
| `results[].parent_name` | The name of the parent category, present on subcategories. |
| `results[].rank` | The numerical display order of the category. |

### Notes

- Leave out the limit parameter to retrieve the entire category hierarchy in a single response.
- The limit parameter accepts positive integers of 1 or greater to truncate the returned list.
- Level-1 categories do not contain a parent_name attribute.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/enterprise-mall-categories.json`](../../../catalog/models/1688/enterprise-mall-categories.json) · Store page: https://www.sandbase.ai/model/1688/enterprise-mall-categories
