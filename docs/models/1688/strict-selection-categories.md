# 1688 Strict Selection Categories API: pricing, parameters and code examples

`1688/strict-selection-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fstrict-selection-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List top-level product categories from the 1688 strict selection catalog. Accepts an optional limit parameter to restrict the number of rows returned.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fstrict-selection-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fstrict-selection-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/strict-selection-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/strict-selection-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/strict-selection-categories", {});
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
	result, err := c.Run(ctx, "1688/strict-selection-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/strict-selection-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint returns the complete list of top-level curated product categories on 1688 in a single response. It requires no mandatory parameters, returning every top-level category by default. An optional limit parameter can shorten the results if fewer entries are needed.

### Use cases

- Map category identifiers to downstream product search and collection pipelines.
- Populate category navigation menus inside wholesale sourcing dashboards.
- Monitor top-level category rankings and organizational structure on 1688.
- Align external inventory taxonomies with official 1688 curated category labels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/strict-selection-categories" \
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
  "action": "strict_selection_categories",
  "count": 24,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:18+00:00",
      "id": "10165",
      "level": 1,
      "name": "男装",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed operation. |
| `count` | The total number of category items included in the response. |
| `platform` | The platform identifier for the source service. |
| `results[].id` | The unique numerical identifier for the category. |
| `results[].level` | The hierarchy depth of the category, where 1 represents a top-level category. |
| `results[].name` | The display name of the category in Simplified Chinese. |
| `results[].rank` | The display ranking or sort order of the category on the platform. |
| `results[].collected_at` | The ISO 8601 timestamp indicating when the category record was extracted. |

### Notes

- Leaving the request body empty returns the full list of top-level categories.
- The limit parameter accepts an integer of 1 or greater to restrict the number of results returned in the list.
- Results return in a single call without cursor or offset pagination.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/strict-selection-categories.json`](../../../catalog/models/1688/strict-selection-categories.json) · Store page: https://www.sandbase.ai/model/1688/strict-selection-categories
