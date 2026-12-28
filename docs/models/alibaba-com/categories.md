# Alibaba.com Category Tree API: pricing, parameters and code examples

`alibaba-com/categories` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fcategories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List Alibaba.com product categories level by level, either from the root tier or under a specified parent category identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/categories", {});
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
	result, err := c.Run(ctx, "alibaba-com/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category_id` | string |  | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |

## Details

This endpoint returns Alibaba.com category hierarchies one level per request. Omit the category identifier to inspect top-level categories, or supply an existing category ID to fetch its immediate subcategories. Each entry specifies its tree depth and whether it is a terminal leaf node.

### Use cases

- Map internal product taxonomies to standard Alibaba.com category identifiers.
- Discover leaf category IDs required to query supplier rankings.
- Build category navigation menus for B2B catalog integration.
- Validate category parameters used across product and request search endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 43,
  "platform": "alibaba_intl",
  "results": [
    {
      "collected_at": "2026-12-27T09:02:20+00:00",
      "id": "36",
      "is_leaf": false,
      "level": 1,
      "name": "Jewelry, Eyewear, Watches & Accessories",
      "platform": "alibaba_intl",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category entries returned in this response. |
| `results[]` | The list of category records returned for the requested hierarchy level. |
| `results[].id` | The unique numerical identifier for the category as a string. |
| `results[].name` | The English display name of the category. |
| `results[].level` | The hierarchy depth of the category, where 1 indicates a top-level category. |
| `results[].is_leaf` | A boolean flag indicating whether the category is a terminal node with no subcategories. |
| `results[].rank` | The sort position of the category relative to other categories at the same level. |
| `results[].collected_at` | The ISO 8601 timestamp indicating when the category record was captured. |

### Notes

- Omit category_id to receive all top-level categories; provide a category_id string to receive its immediate children.
- Entries with is_leaf set to true have no child categories and can be used directly in supplier ranking endpoints.
- The limit parameter accepts a positive integer to cap the number of returned entries.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/categories.json`](../../../catalog/models/alibaba-com/categories.json) · Store page: https://www.sandbase.ai/model/alibaba-com/categories
