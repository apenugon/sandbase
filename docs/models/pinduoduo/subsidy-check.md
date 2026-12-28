# Pinduoduo Ten Billion Subsidy Status API: pricing, parameters and code examples

`pinduoduo/subsidy-check` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsubsidy-check#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up whether specific Pinduoduo products participate in the Ten Billion Subsidy programme using product IDs or product links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fsubsidy-check#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fsubsidy-check#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/subsidy-check", "product_ids": ["1025908306538", "1019823380561"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/subsidy-check', {'product_ids': ['1025908306538', '1019823380561']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/subsidy-check", {
  "product_ids": [
    "1025908306538",
    "1019823380561"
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
	result, err := c.Run(ctx, "pinduoduo/subsidy-check", sandbase.Params{
		"product_ids": []any{"1025908306538", "1019823380561"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/subsidy-check` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `product_ids` | array | yes | The products to check, 1 to 50: an array, or one comma-separated string such as 850985853262,1021932846183; each item can also be a product link carrying goods_id. Duplicates are checked once; more than 50, or an item…  |

## Details

This endpoint returns the Ten Billion Subsidy participation status and ranking for up to 50 Pinduoduo goods in a single call. It requires an array or comma-separated list of product identifiers or URLs. The response preserves the input sequence while deduplicating entries.

### Use cases

- Verify if competitor items hold active Ten Billion Subsidy placements.
- Audit catalog listings to confirm subsidy badge eligibility.
- Track promotional subsidy qualification across multiple SKUs in batch queries.
- Filter e-commerce product feeds based on official subsidy participation status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/subsidy-check" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_ids": ["1025908306538", "1019823380561"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_ids` | array<string> | Yes | The products to check, 1 to 50: an array, or one comma-separated string such as 850985853262,1021932846183; each item can also be a product link carrying goods_id. Duplicates are checked once; more than 50, or an item that is not a product ID, is rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "subsidy_check",
  "count": 2,
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:42:55+00:00",
      "id": "1025908306538",
      "is_subsidy": false,
      "platform": "pinduoduo",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed operation. |
| `count` | The total number of product records returned in the response. |
| `platform` | The target e-commerce platform name. |
| `results[]` | The list of subsidy evaluation records for the requested products. |
| `results[].collected_at` | The ISO timestamp when the product status was checked. |
| `results[].id` | The unique identifier of the evaluated product. |
| `results[].is_subsidy` | A boolean indicating whether the item is in the Ten Billion Subsidy programme. |
| `results[].platform` | The platform associated with the individual product. |
| `results[].rank` | The sequential index of the item based on its position in the request. |

### Notes

- Acceptable inputs include an array of product ID strings, a comma-separated ID string, or product URLs containing goods_id values.
- Requests accept between 1 and 50 product items per query; submissions exceeding 50 entries are rejected.
- Duplicate product identifiers are evaluated only once in the order they first appear.
- The limit parameter restricts the maximum count of returned results to the specified positive integer.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/subsidy-check.json`](../../../catalog/models/pinduoduo/subsidy-check.json) · Store page: https://www.sandbase.ai/model/pinduoduo/subsidy-check
