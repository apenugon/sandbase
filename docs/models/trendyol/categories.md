# Trendyol Category Tree API: pricing, parameters and code examples

`trendyol/categories` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fcategories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List Trendyol product categories, inspect subcategory hierarchies, or search category names across the catalog tree.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/categories", {});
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
	result, err := c.Run(ctx, "trendyol/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Search words in Turkish or English, such as kahve makinesi, up to 100 characters. In shop_products it searches inside the store. In categories it searches category names.  |
| `max_depth` | integer |  | Add this many levels below each category in children, a whole number from 1 to 6. Leave it out for no lower levels.  |
| `parent_id` | string |  | List what is directly under one category, such as 82 (Giyim, clothing): the id on categories rows.  |

## Details

This endpoint returns Trendyol product categories, including category identifiers, depth levels, and direct child counts. By default it outputs top-level categories, but users can supply a parent_id to inspect subcategories, a keyword to search category names, or a max_depth to nest children. Category identifiers from this response link directly to category product and ranking endpoints.

### Use cases

- Mapping category identifiers to query category product listings or rankings.
- Replicating the full Trendyol category hierarchy for catalog navigation.
- Searching specific category branches using Turkish or English keywords.
- Navigating subcategories under a specific root department like apparel or cosmetics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Search words in Turkish or English, such as kahve makinesi, up to 100 characters. In shop_products it searches inside the store. In categories it searches category names. |
| `max_depth` | integer | No | Add this many levels below each category in children, a whole number from 1 to 6. Leave it out for no lower levels. |
| `parent_id` | string | No | List what is directly under one category, such as 82 (Giyim, clothing): the id on categories rows. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 19,
  "platform": "trendyol",
  "results": [
    {
      "child_count": 20,
      "children": [],
      "collected_at": "2026-12-27T08:46:20+00:00",
      "has_children": true,
      "id": "27",
      "level": 0,
      "name": "Aksesuar",
      "platform": "trendyol",
      "rank": 1,
      "ranking_types": [
        "best_seller"
      ],
      "url": "https://www.trendyol.com/aksesuar"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name associated with the endpoint response. |
| `count` | Total number of category records returned in the response. |
| `results[].id` | Unique identifier for the category used as category_id in product endpoints. |
| `results[].name` | Display name of the category in Turkish. |
| `results[].level` | Hierarchy depth of the category starting at 0 for root categories. |
| `results[].has_children` | Flag indicating whether this category has subcategories underneath it. |
| `results[].child_count` | Total count of direct child categories under this category. |
| `results[].children` | Array of nested subcategory objects populated when max_depth is specified. |
| `results[].ranking_types[]` | Available ranking metric types supported by the category. |
| `results[].url` | Web address of the category page on Trendyol. |

### Notes

- Requests with no parameters return the 19 root-level categories.
- This endpoint does not support pagination.
- The max_depth parameter accepts integer values from 1 to 6 to embed nested descendants within children.
- Category id values can be passed directly into category product and ranking endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/categories.json`](../../../catalog/models/trendyol/categories.json) · Store page: https://www.sandbase.ai/model/trendyol/categories
