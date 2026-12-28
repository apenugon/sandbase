# 1688 Gold Manufacturer Categories API: pricing, parameters and code examples

`1688/gold-factories-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fgold-factories-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List top-level category taxonomies for gold manufacturers on 1688 with an optional row limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fgold-factories-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fgold-factories-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/gold-factories-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/gold-factories-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/gold-factories-categories", {});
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
	result, err := c.Run(ctx, "1688/gold-factories-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/gold-factories-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint retrieves the complete list of top-level categories used to classify 1688 gold manufacturers. It outputs category identifiers, names, and rank positions in a single response. Requests accept an optional limit parameter to cap the number of returned records.

### Use cases

- Map internal category identifiers to Chinese industry names for sourcing pipelines.
- Populate category navigation menus in supplier exploration interfaces.
- Select valid category IDs before querying manufacturer listings.
- Audit structural shifts in 1688 primary manufacturer categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/gold-factories-categories" \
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
  "action": "gold_factories_categories",
  "count": 40,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:45:46+00:00",
      "id": "4",
      "level": 1,
      "name": "纺织皮革",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action returned by the system. |
| `count` | The total number of category entries in the results list. |
| `platform` | The marketplace platform associated with the response. |
| `results[].collected_at` | The timestamp when the category record was recorded. |
| `results[].id` | The unique identifier of the manufacturer category. |
| `results[].level` | The numerical tier of the category in the taxonomy hierarchy. |
| `results[].name` | The display name of the category in Simplified Chinese. |
| `results[].platform` | The target platform name for the individual category entry. |
| `results[].rank` | The sorting position of the category on the platform. |

### Notes

- Omit the limit parameter to retrieve every category row in a single response.
- The limit parameter accepts an integer of 1 or greater to restrict the number of results.
- Results return sorted by the rank field in ascending order.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/gold-factories-categories.json`](../../../catalog/models/1688/gold-factories-categories.json) · Store page: https://www.sandbase.ai/model/1688/gold-factories-categories
