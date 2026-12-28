# Amazon Keyword Search Volume API: pricing, parameters and code examples

`amazon/bulk-search-volume` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fbulk-search-volume#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Look up estimated search volume for up to 20 search terms on the Amazon US store.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fbulk-search-volume#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fbulk-search-volume#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/bulk-search-volume", "keywords": ["wireless headphones", "yoga mat", "portable blender"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/bulk-search-volume', {'keywords': ['wireless headphones', 'yoga mat', 'portable blender']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/bulk-search-volume", {
  "keywords": [
    "wireless headphones",
    "yoga mat",
    "portable blender"
  ]
});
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
	result, err := c.Run(ctx, "amazon/bulk-search-volume", sandbase.Params{
		"keywords": []any{"wireless headphones", "yoga mat", "portable blender"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/bulk-search-volume` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keywords` | array | yes | The keywords for bulk_search_volume: 1 to 20, as an array or a comma-separated string, each up to 80 characters and 10 words, such as standing desk. Case is ignored and repeats count once. Only Amazon US search volume…  |

## Details

This endpoint returns search volume estimates for specified product queries on Amazon US. Users provide a list of up to 20 keywords as an array or comma-separated string. Keywords with insufficient search frequency are excluded from the output.

### Use cases

- Assess consumer demand for new product ideas on Amazon US.
- Compare search volume across competing search terms.
- Select high-volume keywords for product listing optimization.
- Filter out low-traffic search queries prior to ad campaign setup.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/bulk-search-volume" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["wireless headphones", "yoga mat", "portable blender"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keywords` | array<string> | Yes | The keywords for bulk_search_volume: 1 to 20, as an array or a comma-separated string, each up to 80 characters and 10 words, such as standing desk. Case is ignored and repeats count once. Only Amazon US search volume is covered; more than 20 keywords, or one that is too long, is rejected before the call runs. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bulk_search_volume",
  "count": 3,
  "platform": "amazon",
  "results": [
    {
      "keyword": "wireless headphones",
      "platform": "amazon",
      "search_volume": 57670
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The operation executed by the endpoint. |
| `count` | The number of keyword records returned in the response. |
| `platform` | The target e-commerce platform name. |
| `results[]` | A list containing search volume details for each matched keyword. |
| `results[].keyword` | The search term evaluated. |
| `results[].platform` | The platform where the search volume was recorded. |
| `results[].search_volume` | The estimated search volume count for the keyword. |

### Notes

- Accepts between 1 and 20 keywords per request as a JSON array or comma-separated string.
- Each keyword must be 80 characters or fewer and contain at most 10 words.
- Only search volume for the Amazon US marketplace is supported.
- Keywords lacking sufficient search volume are omitted from the results list.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/bulk-search-volume.json`](../../../catalog/models/amazon/bulk-search-volume.json) · Store page: https://www.sandbase.ai/model/amazon/bulk-search-volume
