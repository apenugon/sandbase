# Pinduoduo Selection Categories API: pricing, parameters and code examples

`pinduoduo/selection-categories` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fselection-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List Pinduoduo selection categories and promotional classifications across multiple tiers, with an optional record limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fselection-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fselection-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/selection-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/selection-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/selection-categories", {});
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
	result, err := c.Run(ctx, "pinduoduo/selection-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/selection-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the full list of Pinduoduo curated selection categories, including top-level groups and secondary subcategories. Each item contains its category identifier, display label, hierarchy level, and display rank. The request accepts an optional limit parameter to restrict the count of returned entries.

### Use cases

- Map promotional navigation structures from Pinduoduo into external retail catalogs.
- Identify selection category identifiers for featured goods and clearance sections.
- Track category display ranks to inspect promotional priority ordering.
- Synchronize secondary category structures under their top-level parents.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/selection-categories" \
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
  "action": "selection_categories",
  "count": 218,
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:42:59+00:00",
      "id": "-1",
      "level": 1,
      "name": "精选",
      "platform": "pinduoduo",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed API operation. |
| `count` | Total count of category records included in the response. |
| `platform` | Name of the target platform. |
| `results[]` | Array of category objects matching the query. |
| `results[].collected_at` | Timestamp recording when the category entry was captured. |
| `results[].id` | Unique identifier for the category, represented as a string. |
| `results[].level` | Hierarchical level of the category, where 1 indicates a top-level category. |
| `results[].name` | Display name of the category. |
| `results[].platform` | Platform associated with this specific category record. |
| `results[].rank` | Sorting order or display position of the category. |

### Notes

- The endpoint returns the entire selection taxonomy in a single response without pagination.
- The limit parameter must be an integer of 1 or greater and only caps the maximum number of rows returned.
- Negative category identifiers such as -1 and -11 denote special curated groups like featured collections and clearance deals.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/selection-categories.json`](../../../catalog/models/pinduoduo/selection-categories.json) · Store page: https://www.sandbase.ai/model/pinduoduo/selection-categories
