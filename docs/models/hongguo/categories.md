# Hongguo Short Drama Categories API: pricing, parameters and code examples

`hongguo/categories` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fcategories#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

List genre categories for Hongguo short dramas, optionally filtered by production type such as live-action, animated, or AI-generated.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/categories", {});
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
	result, err := c.Run(ctx, "hongguo/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `series_type` | string |  | Which kind: real (live-action), comic (animated) or ai (AI-made); all three when left out. On category_series it also takes manga and defaults to real.  |

## Details

This endpoint returns category metadata for Hongguo short dramas, including category identifiers, Chinese display names, display ranks, and associated production styles. Requests can filter by series format using real, comic, or ai, or leave the parameter blank to retrieve all genres. Results return in a single payload without pagination.

### Use cases

- Look up category identifiers to supply into drama series queries.
- Display genre navigation menus for live-action or animated drama applications.
- Audit ranking changes across drama themes and production categories.
- Synchronize local genre reference tables with Hongguo platform taxonomy.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `series_type` | string | No | Which kind: real (live-action), comic (animated) or ai (AI-made); all three when left out. On category_series it also takes manga and defaults to real. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 75,
  "platform": "hongguo",
  "results": [
    {
      "collected_at": "2026-12-27T08:40:12+00:00",
      "id": "romance",
      "name": "爱情",
      "platform": "hongguo",
      "rank": 1,
      "series_type": "real",
      "series_type_label": "真人剧"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of category records returned in the response. |
| `results[].collected_at` | Timestamp indicating when the category record was recorded. |
| `results[].id` | Unique string identifier for the category. |
| `results[].name` | Display name of the category in Chinese. |
| `results[].rank` | Display order rank of the category within its series type. |
| `results[].series_type` | Machine-readable format code such as real, comic, or ai. |
| `results[].series_type_label` | Localized Chinese label for the drama format. |

### Notes

- Accepts series_type values of real, comic, or ai; omitting it returns all three categories.
- The full list of categories returns in a single response without pagination.
- Setting limit caps the maximum number of items returned in the results array.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/categories.json`](../../../catalog/models/hongguo/categories.json) · Store page: https://www.sandbase.ai/model/hongguo/categories
