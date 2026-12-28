# Walmart Category Tree API: pricing, parameters and code examples

`walmart/categories` · data API · Walmart · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/walmart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=walmart%2Fcategories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List categories from the Walmart US store taxonomy one level at a time using an optional category identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=walmart%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=walmart%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "walmart/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('walmart/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("walmart/categories", {});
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
	result, err := c.Run(ctx, "walmart/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/walmart/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category_id` | string |  | Leave it out for the top level. Pass a row's id (digits, with each lower level joined by an underscore, such as 3944 or 3944_1060825) for the level below it; below the last level the list is empty.  |

## Details

This endpoint returns categories from the Walmart US store taxonomy for a single level per request. Omitting the category identifier returns root-level departments, while supplying a category ID returns its child subcategories. Setting an optional limit truncates the number of returned records.

### Use cases

- Map the full department and aisle hierarchy of the Walmart marketplace.
- Extract category identifiers to filter subsequent catalog and product queries.
- Track category name and taxonomy adjustments over time.
- Build navigation trees for retail analytics and market research platforms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/walmart/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | Leave it out for the top level. Pass a row's id (digits, with each lower level joined by an underscore, such as 3944 or 3944_1060825) for the level below it; below the last level the list is empty. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 21,
  "platform": "walmart",
  "results": [
    {
      "collected_at": "2026-12-27T14:59:26+00:00",
      "id": "4044",
      "level": 1,
      "name": "Home, Furniture & Appliances",
      "platform": "walmart",
      "url": "https://www.walmart.com/browse/4044"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The operation performed by the endpoint. |
| `count` | The total count of category records included in the response. |
| `platform` | The store platform identifier. |
| `results[].collected_at` | The timestamp when the category information was captured. |
| `results[].id` | The unique category identifier used to request lower hierarchy levels. |
| `results[].level` | The numeric depth of the category within the store taxonomy tree. |
| `results[].name` | The human-readable title of the category. |
| `results[].url` | The direct web address to browse this category on Walmart. |

### Notes

- Omit category_id to view top-level categories, or provide an ID with deeper levels joined by underscores (such as 3944_1060825) to view subcategories.
- Querying past the deepest category level returns an empty results list.
- Pagination is not supported; requests return the complete level unless capped by the limit parameter.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/walmart/categories.json`](../../../catalog/models/walmart/categories.json) · Store page: https://www.sandbase.ai/model/walmart/categories
