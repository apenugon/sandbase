# Zhuanzhuan Category, Brand, and Model Catalog API: pricing, parameters and code examples

`zhuanzhuan/categories` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fcategories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List categories, brands, or device models across the Zhuanzhuan catalog based on the selected hierarchy level.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/categories", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `level` | string |  | Which level to list: categories (default), brands in one category or models in one category. The last two need category_id.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `brand_id` | string |  | A brand ID such as 10530 (Apple): the id on brand rows of categories. Leave it out for every brand; in categories it works only when level is models.  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns one tier of the Zhuanzhuan product catalog per request, covering categories, brands within a category, or models within a brand or category. It accepts a hierarchy level selector along with optional category and brand identifiers to navigate the catalog tree. The retrieved identifiers can serve as query filters for search and valuation endpoints.

### Use cases

- Retrieve top-level category identifiers to filter product searches.
- Browse all supported hardware brands listed under a specific category.
- Extract specific device model identifiers for downstream valuation lookups.
- Map out the complete electronics taxonomy for cross-platform catalog matching.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `brand_id` | string | No | A brand ID such as 10530 (Apple): the id on brand rows of categories. Leave it out for every brand; in categories it works only when level is models. |
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |
| `level` | string | No | Which level to list: categories (default), brands in one category or models in one category. The last two need category_id. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 27,
  "platform": "zhuanzhuan",
  "results": [
    {
      "category_id": "101",
      "collected_at": "2026-12-27T08:48:13+00:00",
      "currency": "CNY",
      "group_name": "全部品类",
      "id": "101",
      "image_url": "https://pic3.zhuanstatic.com/zhuanzh/b5c7144f-158a-4502-9336-60b114a7bf66.png",
      "is_hot": true,
      "name": "手机",
      "node_type": "category",
      "platform": "zhuanzhuan",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the catalog operation performed. |
| `count` | Total number of items returned in the results list. |
| `results[].id` | Unique identifier for the catalog category, brand, or model. |
| `results[].category_id` | Identifier of the category associated with the catalog entry. |
| `results[].name` | Display name of the category, brand, or model. |
| `results[].node_type` | Classification of the catalog node, such as category. |
| `results[].rank` | Display rank or sorting position of the catalog item. |
| `results[].is_hot` | Flag indicating whether the catalog item is marked as popular. |
| `results[].image_url` | Direct URL to the icon or image representing the catalog entry. |

### Notes

- Setting level to brands or models requires providing a valid category_id.
- The brand_id parameter is only evaluated when level is set to models.
- Pagination is not supported; all matching items for the selected level return in a single call.
- Using limit only trims the length of the returned array.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/categories.json`](../../../catalog/models/zhuanzhuan/categories.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/categories
