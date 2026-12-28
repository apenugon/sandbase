# 1688 Custom-Made Products API: pricing, parameters and code examples

`1688/custom-made-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fcustom-made-products#inspect)

**Price:** $0.006708 per run in this example (actual price may vary) · **Modes:** sync

List made-to-order factory items from 1688 by tab and category. Returns pricing in CNY, minimum order quantities, production lead times, and available customization options.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006708 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006708)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcustom-made-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcustom-made-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/custom-made-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/custom-made-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/custom-made-products", {});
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
	result, err := c.Run(ctx, "1688/custom-made-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/custom-made-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tab` | string |  | Which list of made-to-order goods to read: recommended (the default) or bestsellers.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page, fewer when some are delisted; each…  |
| `category_id` | string |  | A top-level category ID from custom_made_categories; leave it out for all categories.  |

## Details

This endpoint provides made-to-order goods manufactured by 1688 suppliers. It accepts a ranking tab, an optional top-level category identifier, and a pagination token. Results include order requirements, production timelines, customization services, and buyer engagement metrics.

### Use cases

- Identify manufacturers that support custom sizing, materials, or packaging.
- Compare factory production lead times and minimum order quantities across product categories.
- Track customer demand metrics including annual cart additions and repeat buyer counts.
- Monitor top-ranking and recommended made-to-order goods across supplier categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/custom-made-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A top-level category ID from custom_made_categories; leave it out for all categories. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page, fewer when some are delisted; each page counts as one call. |
| `tab` | string | No | Which list of made-to-order goods to read: recommended (the default) or bestsellers. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "custom_made_products",
  "count": 20,
  "next_page_token": "pt1.d2MUL8BfziLaC7RYxUhImzA46vg7WeSlD8hAgcYaOLvNSw6EzVUpEn6Bg-Z8xidpxqQ_92eyQXXL1FSzrpSqpGDmyswwa9QwW1exthy3mmwvX0OVB9-7T0I83kvZBiMp06Eja1WMi0_14Os666mglAcho...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "bookmark_1y_count": 68,
      "cart_add_1y_count": 201,
      "collected_at": "2026-12-27T14:46:24+00:00",
      "currency": "CNY",
      "custom_services": [
        {
          "name": "来样仿香",
          "option_count": 1
        }
      ],
      "good_rate": 100,
      "id": "923404144989",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01xPg7tw29YEsD8ZtWj_!!2219801778079-0-cib.jpg"
      ],
      "is_sponsored": false,
      "min_order_quantity": 1,
      "platform": "1688",
      "price": 5,
      "production_lead_days": 2,
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "repeat_buyer_180d_count": 2,
      "review_count": 9,
      "sales_1y_count": 159,
      "sales_90d_count": 42,
      "shop_sales_rank": 19,
      "title": "真我香水香精补充原液日用洗护原料源头工厂供应高浓度天然香精",
      "unit": "瓶",
      "url": "https://detail.1688.com/offer/923404144989.html",
      "want_1y_count": 269
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the product listing. |
| `results[].price` | Item unit price denominated in CNY. |
| `results[].min_order_quantity` | Minimum unit count required for an order. |
| `results[].production_lead_days` | Number of days the factory takes to manufacture the order. |
| `results[].custom_services[].name` | Description of the customization service provided by the supplier. |
| `results[].custom_services[].option_count` | Count of available variations for the custom service. |
| `results[].cart_add_1y_count` | Number of times buyers added the product to their cart in the past year. |
| `results[].sales_1y_count` | Total units sold over the past year. |
| `results[].good_rate` | Percentage score representing positive buyer ratings. |
| `next_page_token` | Pagination string to provide in the subsequent request to load more items. |

### Notes

- Each request yields up to 20 listings, with fewer items returned if products have been delisted.
- Retrieve subsequent pages by passing next_page_token into page_token with all other parameters unchanged.
- Product positions change frequently between calls, so filter results by id to eliminate duplicates.
- Prices are listed in Chinese Yuan (CNY).

### Pricing

$0.006708 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/custom-made-products.json`](../../../catalog/models/1688/custom-made-products.json) · Store page: https://www.sandbase.ai/model/1688/custom-made-products
