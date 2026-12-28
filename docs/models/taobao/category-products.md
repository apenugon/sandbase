# Taobao Category Products API: pricing, parameters and code examples

`taobao/category-products` · data API · Taobao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/taobao.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=taobao%2Fcategory-products#inspect)

**Price:** $0.028791 per run in this example (actual price may vary) · **Modes:** sync

List the top 20 items featured on a Taobao category page using a category identifier or page link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.028791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.028791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=taobao%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=taobao%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taobao/category-products", "category_id": "50005050"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taobao/category-products', {'category_id': '50005050'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("taobao/category-products", {
  "category_id": "50005050"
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
	result, err := c.Run(ctx, "taobao/category-products", sandbase.Params{
		"category_id": "50005050",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/taobao/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category_id` | string | yes | A Taobao category for category_products: the number in a category page link www.taobao.com/list/category/<number>.htm, such as 50005050 for Bluetooth earphones, or that link; numbers from parent_categories work too.…  |

## Details

This endpoint returns the initial 20 products displayed on a designated Taobao category page in platform ranking order. It provides item metadata including titles, prices, image links, shop details, ratings, and category totals. Input requires a category identifier number or the full category page URL.

### Use cases

- Track top-ranked items within specific e-commerce product categories.
- Monitor storefront distribution and pricing for leading items in a category.
- Extract taxonomy breadcrumbs and total item counts for catalog mapping.
- Sample category-level inventory for consumer goods research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taobao/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "50005050"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A Taobao category for category_products: the number in a category page link www.taobao.com/list/category/<number>.htm, such as 50005050 for Bluetooth earphones, or that link; numbers from parent_categories work too. Most back-office numbers in a product's category_ids have no category page and return an empty result. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_products",
  "count": 20,
  "platform": "taobao",
  "results": [
    {
      "category_ids": [
        "50011972"
      ],
      "category_name": "蓝牙耳机",
      "category_total_count": 157393,
      "collected_at": "2026-12-27T14:56:01+00:00",
      "currency": "CNY",
      "free_shipping": false,
      "id": "1079352038299",
      "image_urls": [
        "https://img.alicdn.com/imgextra/i3/2215824413675/O1CN01E5GhXKqZBrE1chua_!!4611686018427384811-0-item_pic.jpg"
      ],
      "item_as_described_rating": 4.91,
      "parent_categories": [
        {
          "category_id": "50018908",
          "category_name": "影音电器"
        }
      ],
      "platform": "taobao",
      "price": 118,
      "rank": 1,
      "shop_id": "503709453",
      "shop_name": "腔调会员精选旗舰店",
      "title": "爱国者蓝牙耳机半入耳式2026新款降噪高音质无线运动超长续航游戏",
      "url": "https://item.taobao.com/item.htm?id=1079352038299"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique item identifier on Taobao. |
| `results[].title` | The title or display name of the listed product. |
| `results[].price` | The current item price in Chinese Yuan. |
| `results[].rank` | The display rank position of the product on the category page. |
| `results[].shop_name` | The name of the store offering the product. |
| `results[].item_as_described_rating` | The store review score measuring item description accuracy. |
| `results[].category_total_count` | The total number of items currently on sale within the category. |
| `results[].parent_categories[].category_name` | The name of an ancestor category in the taxonomy hierarchy. |

### Notes

- Accepts either a category ID number (such as 50005050) or a complete category page link.
- The platform provides only the first 20 products without options for additional pages, custom sorting, sales numbers, or inventory counts.
- Category IDs that lack a dedicated category page return an empty results list.
- The limit parameter restricts the number of returned items up to 20 and never retrieves extra records.

### Pricing

$0.028791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/taobao/category-products.json`](../../../catalog/models/taobao/category-products.json) · Store page: https://www.sandbase.ai/model/taobao/category-products
