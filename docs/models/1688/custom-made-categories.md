# 1688 Custom-Made Product Categories API: pricing, parameters and code examples

`1688/custom-made-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fcustom-made-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List top-level product categories for custom-made goods on 1688. Takes an optional limit parameter to restrict the total number of returned category records.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcustom-made-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcustom-made-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/custom-made-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/custom-made-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/custom-made-categories", {});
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
	result, err := c.Run(ctx, "1688/custom-made-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/custom-made-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint returns the complete top-level category taxonomy for 1688 custom manufacturing and customizable items. Requests can include an optional limit parameter to cap the number of returned entries. Supplying an empty body returns the entire category hierarchy in a single response.

### Use cases

- Map 1688 custom manufacturing categories to internal catalog taxonomies.
- Populate category selector menus in custom sourcing and procurement tools.
- Monitor rank ordering and catalog classification changes across custom manufacturing sectors.
- Filter supplier discovery pipelines by high-level custom production categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/custom-made-categories" \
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
  "action": "custom_made_categories",
  "count": 48,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:23+00:00",
      "id": "71",
      "level": 1,
      "name": "汽摩配件",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name identifying the endpoint request. |
| `count` | Total count of category items returned in the response. |
| `platform` | Source platform identifier for the data. |
| `results[]` | List of category objects matching the query. |
| `results[].id` | Unique numerical identifier for the custom category. |
| `results[].name` | Display name of the category in Chinese. |
| `results[].level` | Taxonomy depth level of the category. |
| `results[].rank` | Display sorting rank of the category. |
| `results[].collected_at` | Timestamp indicating when the category record was captured. |

### Notes

- The limit parameter accepts positive integers of 1 or higher to restrict the returned row count.
- Leaving out the limit parameter returns every available category row in one response.
- All records returned by this endpoint belong to level 1 of the category hierarchy.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/custom-made-categories.json`](../../../catalog/models/1688/custom-made-categories.json) · Store page: https://www.sandbase.ai/model/1688/custom-made-categories
