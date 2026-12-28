# Pinterest Product Categories API: pricing, parameters and code examples

`pinterest/product-categories` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fproduct-categories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List the taxonomy of Pinterest product categories including category identifiers, hierarchical relationships, and display ranks without requiring input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fproduct-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fproduct-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/product-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/product-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/product-categories", {});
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
	result, err := c.Run(ctx, "pinterest/product-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/product-categories` with the body above minus `model`.

## Details

This endpoint returns the directory of shopping categories used on Pinterest. Each record includes category names, hierarchy levels, parent identifiers, and associated child category identifiers. The endpoint accepts an empty request with no parameters.

### Use cases

- Map internal e-commerce inventory categories to standard Pinterest catalog classifications.
- Build hierarchical category navigation trees for catalog feed configuration.
- Track category taxonomy structures across Pinterest shopping features.
- Normalize product metadata against official Pinterest category identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/product-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_categories",
  "count": 383,
  "platform": "pinterest",
  "results": [
    {
      "child_ids": [
        "1221"
      ],
      "collected_at": "2026-12-27T18:15:25+00:00",
      "id": "1003",
      "level": 2,
      "name": "Accessories",
      "parent_id": "1181",
      "platform": "pinterest",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of product categories returned in the response. |
| `results[].id` | The unique identifier for the category. |
| `results[].name` | The display name of the product category. |
| `results[].level` | The hierarchical depth level of the category in the taxonomy tree. |
| `results[].parent_id` | The unique identifier of the direct parent category. |
| `results[].child_ids[]` | The category identifier of a subcategory nested directly under this category. |
| `results[].rank` | The ordering position of the category at its current hierarchy level. |
| `results[].collected_at` | The timestamp indicating when the category record was retrieved. |

### Notes

- No request parameters or body arguments are required.
- Category hierarchy is structured through parent_id and child_ids associations.
- The full list of available categories is returned in a single response array.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/product-categories.json`](../../../catalog/models/pinterest/product-categories.json) · Store page: https://www.sandbase.ai/model/pinterest/product-categories
