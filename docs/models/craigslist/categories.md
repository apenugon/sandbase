# Craigslist Category Tree API: pricing, parameters and code examples

`craigslist/categories` · data API · Craigslist · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/craigslist.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=craigslist%2Fcategories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List all Craigslist subcategories at their lowest level alongside their three-letter codes and parent section names. Accepts an optional limit parameter to cap the number of returned rows.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "craigslist/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('craigslist/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("craigslist/categories", {});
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
	result, err := c.Run(ctx, "craigslist/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/craigslist/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the complete directory of leaf-level Craigslist categories ordered by platform rank in a single payload. It supplies the category code, full name, identifier, and parent section type for each entry. No required inputs are needed, though an optional limit can restrict output size.

### Use cases

- Map three-letter category abbreviations to human-readable names when displaying classified listings.
- Populate category selector dropdown menus in search and browsing interfaces.
- Group categories by parent section types such as housing, jobs, or community.
- Validate category codes used across listing scrapers and ingest pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/craigslist/categories" \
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
  "action": "categories",
  "count": 178,
  "platform": "craigslist",
  "results": [
    {
      "category": "apa",
      "category_id": "1",
      "collected_at": "2026-12-27T08:38:15+00:00",
      "name": "apartments / housing for rent",
      "platform": "craigslist",
      "rank": 1,
      "type": "housing"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category records returned in the response. |
| `results[].category` | The three-letter abbreviation representing the specific category, such as apa or com. |
| `results[].category_id` | The internal numerical identifier for the category. |
| `results[].name` | The full display title of the category. |
| `results[].rank` | The sort order position of the category on the platform. |
| `results[].type` | The parent section the category belongs to, such as housing or community. |
| `results[].collected_at` | The ISO 8601 timestamp when the category entry was recorded. |

### Notes

- Returns all leaf categories in a single response without pagination.
- The limit parameter accepts an integer of 1 or greater to restrict the number of results returned.
- Broad section aggregates such as sss (all for sale) and jjj (all jobs) are excluded from the dataset.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/craigslist/categories.json`](../../../catalog/models/craigslist/categories.json) · Store page: https://www.sandbase.ai/model/craigslist/categories
