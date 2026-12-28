# Pinduoduo Category Products API: pricing, parameters and code examples

`pinduoduo/category-products` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fcategory-products#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

List Pinduoduo products within a designated category, returning pricing tiers, sales metrics, and merchant details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/category-products", "category_id": "9975"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/category-products', {'category_id': '9975'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/category-products", {
  "category_id": "9975"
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
	result, err := c.Run(ctx, "pinduoduo/category-products", sandbase.Params{
		"category_id": "9975",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order: relevance (the platform's default order, used when left out), popular (best-selling first) or price_asc (lowest price after discounts first). There is no price-descending order. The finest categories of the…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page, each page counts as one call; the…  |
| `category_id` | string | yes | The category: an id from categories at any level (such as 9975 for food or 22311 for farm machinery parts) or from selection_categories (such as 15 for household goods, -1 for the featured picks or 1 for food).…  |

## Details

This endpoint retrieves paginated product listings associated with a specific category ID on Pinduoduo. Results include titles, group and single prices, available coupons, sales labels, and seller ratings. Requests require a category ID and accept optional sorting and pagination tokens.

### Use cases

- Track category-level pricing trends across standard, group, and single-buyer rates.
- Monitor best-selling items and merchant performance metrics within specific niches.
- Identify active promotional discounts and coupon availability across category catalogs.
- Collect product and shop identifiers to feed into downstream item-detail lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "9975"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | The category: an id from categories at any level (such as 9975 for food or 22311 for farm machinery parts) or from selection_categories (such as 15 for household goods, -1 for the featured picks or 1 for food). Integers only, negative ones included; an ID in neither list returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page, each page counts as one call; the finest (third-level) categories of the tree have only one page. |
| `sort` | string | No | Sort order: relevance (the platform's default order, used when left out), popular (best-selling first) or price_asc (lowest price after discounts first). There is no price-descending order. The finest categories of the tree ignore the sort and come in the platform's order. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_products",
  "count": 20,
  "next_page_token": "pt1.bnXc0nejoCNSsmFl26d8SiDMxbVYQ7VsmNa7BxeXQ4AWuVX2zLdljuwis01yff7eoQCjMchp1sRKsUzm3w2hCeVqhmd4KNK1jRJWG48IkbS7TaUr301rhso5KN8XoxnIO1M5yM8U06AFkDmPK_5EnEBo5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinduoduo",
  "results": [
    {
      "category_ids": [
        "6883"
      ],
      "collected_at": "2026-12-27T08:43:07+00:00",
      "coupon_discount": 200,
      "coupon_price": 99,
      "currency": "CNY",
      "desc_rating_level": "高",
      "display_price": 99,
      "display_sales_count": 10000,
      "display_sales_count_estimated": true,
      "has_coupon": true,
      "id": "620417259910",
      "image_urls": [
        "https://img.pddpic.com/mms-goods-image/2026-07-31/d83b44d9-c52a-4432-894b-1a53f9d8b5d4.jpeg.a.jpeg"
      ],
      "logistics_rating_level": "高",
      "original_price": 701,
      "platform": "pinduoduo",
      "price": 299,
      "rank": 1,
      "sales_count_label": "1万+",
      "service_rating_level": "高",
      "shop_id": "159705831",
      "shop_name": "官栈滋补旗舰店",
      "shop_sn": "CgI2WRIIS0xJNU5SeWUaEMQUxQZasiXD9zEYnZhkn88iENLZtTPMSalI/iIMWJ21CuQoAjAC",
      "single_buy_price": 309,
      "title": "【新年礼盒】官栈胶原花胶即食鱼胶原蛋白营养品滋补送礼客户长辈",
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=620417259910"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier. |
| `results[].title` | Full display title of the product listing. |
| `results[].price` | Group-order price shown on the platform in CNY. |
| `results[].single_buy_price` | Price in CNY when buying the item individually without joining a group. |
| `results[].display_price` | Final price shown after applying subsidies, discounts, and claimable coupons. |
| `results[].has_coupon` | Indicates whether a claimable coupon is available for the listing. |
| `results[].sales_count_label` | Raw text label displaying sales volume as displayed on the platform. |
| `results[].shop_id` | Identifier of the merchant shop, which may be missing for items sold directly by the platform. |
| `results[].category_ids[]` | Internal taxonomy identifiers assigned to the individual product. |
| `next_page_token` | Cursor token passed into subsequent calls to retrieve the next page of results. |

### Notes

- Input category IDs must match an ID from categories or selection_categories; any other value returns an empty result.
- Each page yields up to 20 products; pass next_page_token into page_token while keeping other parameters identical to advance.
- Third-level leaf categories return a single page of 20 items in default platform order, ignoring the sort parameter and omitting shop attributes.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/category-products.json`](../../../catalog/models/pinduoduo/category-products.json) · Store page: https://www.sandbase.ai/model/pinduoduo/category-products
