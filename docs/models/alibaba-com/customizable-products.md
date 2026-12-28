# Alibaba.com Customizable Products API: pricing, parameters and code examples

`alibaba-com/customizable-products` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fcustomizable-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List items from the Alibaba.com Fast Customization channel with low minimum order quantities and branding options, optionally filtered by category ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fcustomizable-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fcustomizable-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/customizable-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/customizable-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/customizable-products", {});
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
	result, err := c.Run(ctx, "alibaba-com/customizable-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/customizable-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category_id` | string |  | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |

## Details

Returns product listings from the Alibaba.com Fast Customization channel featuring low minimum orders and custom logo, pattern, or packaging options. Supplying a top-level category ID limits the results to that department, while omitting it queries the entire channel. A single request delivers the full list of products without pagination.

### Use cases

- Identify products with low minimum order quantities that support custom logo printing.
- Monitor base prices and dispatch timeframes for custom-packaged merchandise.
- Compare store ratings of suppliers providing on-demand product customization.
- Track top-selling custom products across different top-level categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/customizable-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "customizable_products",
  "count": 118,
  "platform": "alibaba_intl",
  "results": [
    {
      "collected_at": "2026-12-27T09:01:57+00:00",
      "currency": "USD",
      "customization_options": [
        "Logo/Pattern"
      ],
      "delivery_label": "Delivery by Jan 25",
      "dispatch_days": 5,
      "id": "1601286432649",
      "image_urls": [
        "https://s.alicdn.com/@sc04/kf/H3bae695b67c044ec9343113bccc7e668j.jpg"
      ],
      "is_sponsored": false,
      "min_order_quantity": 2,
      "min_order_quantity_label": "2",
      "platform": "alibaba_intl",
      "price": 1.65,
      "price_label": "$1.65",
      "price_max": 1.65,
      "price_min": 1.65,
      "rank": 1,
      "rank_label": "Most popular in Lipstick",
      "sales_count": 790,
      "sales_count_estimated": true,
      "sales_count_label": "790+ sold",
      "shop_rating": 4.5,
      "title": "Custom Private Label Mineral Clear Lip Gloss Vegan Moisturizing Liquid Lipgloss with Shiny Finish",
      "url": "https://www.alibaba.com/product-detail/Custom-Private-Label-Mineral-Clear-Lip_1601286432649.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of product listings returned in the response. |
| `results[].id` | Unique product identifier. |
| `results[].title` | Title of the product listing. |
| `results[].customization_options[]` | Supported customization types, such as logo, pattern, or packaging. |
| `results[].min_order_quantity` | Minimum unit count required to place an order. |
| `results[].price` | Current unit price in the listed currency. |
| `results[].dispatch_days` | Number of days required for the supplier to dispatch the order. |
| `results[].shop_rating` | Store rating on a five-point scale. |
| `results[].sales_count` | Estimated total number of units sold. |

### Notes

- The category_id parameter only accepts top-level category IDs formatted as digit strings.
- The entire result set is returned in one call; pagination is not supported.
- Setting the limit parameter restricts the count of returned items without changing the underlying query.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/customizable-products.json`](../../../catalog/models/alibaba-com/customizable-products.json) · Store page: https://www.sandbase.ai/model/alibaba-com/customizable-products
