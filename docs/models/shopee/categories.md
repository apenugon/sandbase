# Shopee Category Tree API: pricing, parameters and code examples

`shopee/categories` · data API · Shopee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shopee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shopee%2Fcategories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List the full category hierarchy for a specific regional Shopee store.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopee/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopee/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shopee/categories", {});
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
	result, err := c.Run(ctx, "shopee/categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shopee/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | Sets the region code and takes precedence over region and URL inference. For search, profile, shop and shop_info, defaults to id (Indonesia) when unspecified; shop_info reads it from the domain when you pass a shop…  |

## Details

This endpoint returns the complete product category taxonomy for a chosen Shopee regional marketplace in a single response. It provides category IDs, localized names, hierarchy levels, parent linkages, and category icons. You can specify the store region and optionally cap the maximum number of returned rows.

### Use cases

- Mapping external product catalog taxonomies to Shopee regional categories.
- Validating category IDs for catalog navigation or search filtering.
- Extracting localized category labels in the native language of each store.
- Building hierarchical breadcrumb navigation for cross-border e-commerce catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopee/categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Sets the region code and takes precedence over region and URL inference. For search, profile, shop and shop_info, defaults to id (Indonesia) when unspecified; shop_info reads it from the domain when you pass a shop link. Configured domain detection includes sg, my, th, ph, vn, br, tw, mx, co, and cl, though a recognized domain does not guarantee data for every region. shop_info, product_specs and reviews accept only tw, vn, sg, my, ph, th, id, br and mx, and shop_info and reviews reject any other value. product_detail, product_specs and reviews usually read the region from the product URL, and a product is only found in its own market. categories, search_suggest and home_feed accept tw, vn, sg, my, ph, th, id, br and mx and default to sg; trending_searches accepts the same except br, where Shopee shows no trending searches. For these four, uppercase codes are accepted and other values are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "categories",
  "count": 260,
  "platform": "shopee",
  "results": [
    {
      "collected_at": "2026-12-27T14:54:56+00:00",
      "id": "11012819",
      "image_url": "https://down-sg.img.susercontent.com/file/567b6dc3d7ebd8d1a3fd18b84ea47d9a",
      "level": 1,
      "name": "Women's Apparel",
      "platform": "shopee"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category items included in the response. |
| `results[].id` | The unique identifier assigned to the category in the requested store. |
| `results[].name` | The display name of the category in the regional store's local language. |
| `results[].level` | The depth level of the category in the tree hierarchy, starting at 1 for top-level categories. |
| `results[].parent_id` | The identifier of the immediate parent category, omitted for top-level categories. |
| `results[].image_url` | The hosted URL of the category icon or thumbnail image. |
| `results[].collected_at` | The ISO timestamp marking when the category data was retrieved. |

### Notes

- Supported values for country are tw, vn, sg, my, ph, th, id, br, and mx; omitting country defaults to sg.
- The entire category tree is returned in a single payload without pagination, with parent categories ordered before their children.
- Category identifiers and naming conventions differ between regional stores and match the native language of the market.
- Using limit truncates the output to at most the specified number of records rather than controlling pagination pages.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopee/categories.json`](../../../catalog/models/shopee/categories.json) · Store page: https://www.sandbase.ai/model/shopee/categories
