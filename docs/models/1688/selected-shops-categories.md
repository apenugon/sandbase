# 1688 Must-Buy Shop List Categories API: pricing, parameters and code examples

`1688/selected-shops-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fselected-shops-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List product categories available in 1688 must-buy store rankings for a specified ranking type.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fselected-shops-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fselected-shops-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/selected-shops-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/selected-shops-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/selected-shops-categories", {});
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
	result, err := c.Run(ctx, "1688/selected-shops-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/selected-shops-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |
| `rank_type` | string |  | Which list's categories to return, with the same values as on selected_shops (hot_sales when left out).  |

## Details

This endpoint retrieves the complete list of categories featured in 1688 must-buy shop rankings. Users can specify a ranking type or restrict the total row count using the limit parameter. The returned category identifiers can be used directly in shop ranking queries.

### Use cases

- Retrieve category identifiers to filter must-buy store rankings by product vertical.
- Track top-ranked categories displayed on the 1688 marketplace.
- Map Chinese category names to their respective numeric identifiers for catalog matching.
- Automate category selection for downstream store performance analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/selected-shops-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `rank_type` | string | No | Which list's categories to return, with the same values as on selected_shops (hot_sales when left out). |
| `limit` | integer | No | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "selected_shops_categories",
  "count": 2365,
  "platform": "alibaba1688",
  "results": [
    {
      "category_id": "1037859",
      "category_name": "女士三角裤",
      "collected_at": "2026-12-27T14:44:59+00:00",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed API action. |
| `count` | Total number of category entries returned in the response. |
| `platform` | Identifier of the source platform. |
| `results[].category_id` | Unique numeric identifier for the category. |
| `results[].category_name` | Display name of the category in Chinese. |
| `results[].collected_at` | ISO 8601 timestamp recording when the ranking entry was gathered. |
| `results[].platform` | Marketplace platform associated with the item. |
| `results[].rank` | Ordinal position of the category in the specified list. |

### Notes

- The rank_type parameter defaults to hot_sales when omitted.
- The limit parameter accepts positive integers to truncate the returned rows.
- Leaving out the limit parameter outputs the entire category list in one response.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/selected-shops-categories.json`](../../../catalog/models/1688/selected-shops-categories.json) · Store page: https://www.sandbase.ai/model/1688/selected-shops-categories
