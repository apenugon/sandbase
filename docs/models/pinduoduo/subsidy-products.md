# Pinduoduo Ten Billion Subsidy Products API: pricing, parameters and code examples

`pinduoduo/subsidy-products` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsubsidy-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List products featured in the Pinduoduo Ten Billion Subsidy section with optional item truncation. Accepts an optional limit parameter to cap the number of returned records.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fsubsidy-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fsubsidy-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/subsidy-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/subsidy-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/subsidy-products", {});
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
	result, err := c.Run(ctx, "pinduoduo/subsidy-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/subsidy-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the standardized, non-personalized product selection from the Pinduoduo Ten Billion Subsidy feed. Each entry contains item identifiers, discounted prices, category hierarchies, and remaining inventory counts. The request requires no mandatory parameters, though callers can supply a limit to restrict the total items returned.

### Use cases

- Track subsidised consumer goods prices over time across retail categories.
- Monitor stock availability and displayed sales labels on prominent deals.
- Map promotional items to an internal catalog using returned category identifiers.
- Assess platform discount margins when original baseline prices are present.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/subsidy-products" \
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
  "action": "subsidy_products",
  "count": 18,
  "platform": "pinduoduo",
  "results": [
    {
      "category_ids": [
        "8172"
      ],
      "collected_at": "2026-12-27T08:42:40+00:00",
      "currency": "CNY",
      "id": "1036010436876",
      "image_urls": [
        "https://img.pddpic.com/gaudit-image/2026-12-07/981d97338efe60a443f7028c0b48235e.jpeg"
      ],
      "is_on_sale": true,
      "platform": "pinduoduo",
      "price": 10.5,
      "purchasable_count": 33814,
      "rank": 1,
      "sales_count_label": "已抢3.4万+件",
      "title": "【农蔬晨】云南四季豆角蔬菜露天四季豆孕妇便宜蔬菜筋豆净重5斤",
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1036010436876"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on Pinduoduo. |
| `results[].title` | Full name of the product. |
| `results[].price` | Subsidized price of the product in Chinese yuan. |
| `results[].original_price` | Pre-discount price in Chinese yuan, omitted when not displayed by the platform. |
| `results[].subsidy_amount` | Deduction amount provided by the subsidy program in Chinese yuan. |
| `results[].purchasable_count` | Available inventory quantity remaining for order. |
| `results[].sales_count_label` | Formatted text showing the platform-reported sales volume. |
| `results[].category_ids[]` | Numerical category identifier ordered from top level down. |
| `results[].is_on_sale` | Boolean flag indicating whether the item is active and available. |

### Notes

- This endpoint does not support pagination, sorting, or category filtering.
- All requests receive the same public feed without personalization.
- Setting the limit parameter only truncates the output array and never retrieves additional products beyond the default batch.
- The fields original_price and subsidy_amount are absent for products that lack a listed pre-discount baseline.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/subsidy-products.json`](../../../catalog/models/pinduoduo/subsidy-products.json) · Store page: https://www.sandbase.ai/model/pinduoduo/subsidy-products
