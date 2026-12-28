# 1688 Expert Choice Categories API: pricing, parameters and code examples

`1688/expert-choice-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fexpert-choice-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the full category tree for 1688 expert choice items, including category levels and parent associations. Accepts an optional limit parameter to cap the number of returned rows.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fexpert-choice-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fexpert-choice-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/expert-choice-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/expert-choice-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/expert-choice-categories", {});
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
	result, err := c.Run(ctx, "1688/expert-choice-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/expert-choice-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint returns the complete category hierarchy used in 1688 expert choice selections in a single call. Each entry provides the category name, hierarchy level, display rank, and parent relationships. Requests require no mandatory parameters, though an optional limit can restrict the result size.

### Use cases

- Map 1688 expert choice taxonomy into internal product catalog trees.
- Build multi-level dropdown filters for product sourcing interfaces.
- Identify category identifiers needed for targeted expert choice product queries.
- Analyze the structural depth and organization of curated wholesale categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/expert-choice-categories" \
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
  "action": "expert_choice_categories",
  "count": 1288,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:08+00:00",
      "id": "4312376",
      "level": 1,
      "name": "劳保防护",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of category rows returned in the response. |
| `results[].id` | Unique identifier for the category. |
| `results[].name` | Name of the category. |
| `results[].level` | Depth level of the category within the hierarchy tree, starting at 1 for top-level categories. |
| `results[].rank` | Display order rank of the category. |
| `results[].parent_id` | Identifier of the parent category, omitted for level 1 categories. |
| `results[].parent_name` | Name of the parent category, omitted for level 1 categories. |
| `results[].collected_at` | ISO 8601 timestamp indicating when the category record was captured. |

### Notes

- Passing an empty request body returns the entire category tree in a single response.
- Set limit to a positive integer to truncate the number of rows returned.
- Root categories have level set to 1 and do not contain parent_id or parent_name fields.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/expert-choice-categories.json`](../../../catalog/models/1688/expert-choice-categories.json) · Store page: https://www.sandbase.ai/model/1688/expert-choice-categories
