# 1688 Top Supplier Ranking Categories API: pricing, parameters and code examples

`1688/top-suppliers-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Ftop-suppliers-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the category hierarchy for 1688 top supplier rankings, including category levels, identifiers, and parent relationships.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ftop-suppliers-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ftop-suppliers-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/top-suppliers-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/top-suppliers-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/top-suppliers-categories", {});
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
	result, err := c.Run(ctx, "1688/top-suppliers-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/top-suppliers-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint returns the full category taxonomy used on 1688 top supplier leaderboards. It provides category names, ranking positions, depth levels, and parent category mappings in one response. The request body is optional, with an optional limit parameter to restrict the row count.

### Use cases

- Map 1688 supplier ranking categories to an internal product taxonomy.
- Identify parent-child category structures across 1688 supplier leaderboards.
- Populate category filters and dropdown menus for wholesale supplier dashboards.
- Locate category identifiers needed to query specific supplier ranking lists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/top-suppliers-categories" \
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
  "action": "top_suppliers_categories",
  "count": 340,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:45:58+00:00",
      "id": "2",
      "level": 1,
      "name": "食品酒水",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the completed query action. |
| `count` | The total number of category records returned in the response. |
| `platform` | The source platform identifier. |
| `results[].id` | The unique identifier of the category. |
| `results[].name` | The localized name of the category. |
| `results[].level` | The hierarchical depth of the category, where 1 represents a top-level category. |
| `results[].rank` | The display rank position assigned to the category. |
| `results[].parent_id` | The identifier of the direct parent category, omitted for top-level categories. |
| `results[].parent_name` | The name of the direct parent category, omitted for top-level categories. |
| `results[].collected_at` | The ISO 8601 timestamp indicating when the category record was retrieved. |

### Notes

- Leaving the request body empty returns the entire category hierarchy in a single call.
- The limit parameter accepts an integer of 1 or greater to truncate the number of items in the results list.
- Top-level categories have level 1 and do not include parent_id or parent_name fields.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/top-suppliers-categories.json`](../../../catalog/models/1688/top-suppliers-categories.json) · Store page: https://www.sandbase.ai/model/1688/top-suppliers-categories
