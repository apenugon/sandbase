# Amazon Best Sellers Category Tree API: pricing, parameters and code examples

`amazon/categories` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fcategories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List one tier of the Amazon US Best Sellers category tree per request using an optional parent category identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/categories", {});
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
	result, err := c.Run(ctx, "amazon/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category_id` | string |  | Leave it out for the top level of the Amazon US Best Sellers tree. Pass a row's id, such as electronics or electronics/281407, for the level below it; below the last level the list is empty.  |

## Details

This endpoint returns one level of the Amazon US Best Sellers category taxonomy per call. Provide a category identifier to inspect its subcategories, or omit it to retrieve the top-level departments. Below the deepest level, the endpoint returns an empty results list.

### Use cases

- Map the entire Amazon US Best Sellers taxonomy by recursively traversing category identifiers.
- Discover subcategory branches under specific departments such as electronics or appliances.
- Collect canonical Amazon Best Sellers URLs for targeted category tracking.
- Display interactive navigation menus matching Amazon US department structures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | Leave it out for the top level of the Amazon US Best Sellers tree. Pass a row's id, such as electronics or electronics/281407, for the level below it; below the last level the list is empty. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 40,
  "platform": "amazon",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:57+00:00",
      "id": "amazon-devices",
      "level": 1,
      "name": "Amazon Devices & Accessories",
      "platform": "amazon",
      "url": "https://www.amazon.com/gp/bestsellers/amazon-devices/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the action executed by the endpoint. |
| `count` | The total number of category items returned in the results array. |
| `platform` | The target marketplace name, set to amazon. |
| `results[].id` | The unique identifier of the category used to query its child categories. |
| `results[].level` | The hierarchical depth of the category in the tree, starting at 1 for top-level departments. |
| `results[].name` | The display name of the category. |
| `results[].url` | The full Amazon web address for the Best Sellers page of this category. |
| `results[].collected_at` | The timestamp indicating when the category record was retrieved. |

### Notes

- Omit category_id to inspect top-level categories, or pass a category identifier to fetch its immediate subcategories.
- The results array is empty when querying a leaf category that has no further child categories.
- The limit parameter caps the returned list size but does not provide offset or cursor pagination.
- This endpoint covers the Amazon US store exclusively.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/categories.json`](../../../catalog/models/amazon/categories.json) · Store page: https://www.sandbase.ai/model/amazon/categories
