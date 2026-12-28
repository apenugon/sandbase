# 1688 Cross-Border Product Recommendations API: pricing, parameters and code examples

`1688/crossborder-recommend-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fcrossborder-recommend-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve cross-border product recommendation feeds from 1688 with pricing, minimum order quantities, and store metrics using optional category or destination site filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcrossborder-recommend-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fcrossborder-recommend-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/crossborder-recommend-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/crossborder-recommend-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/crossborder-recommend-products", {});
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
	result, err := c.Run(ctx, "1688/crossborder-recommend-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/crossborder-recommend-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `site` | string |  | Destination code: keep products the cross-border channel recommends for one country or region. 230143675 Vietnam, 230143681 South Korea, 230143685 Japan, 230143688 Thailand, 230143696 Indonesia, 230143682 Kazakhstan,…  |
| `filters` | string |  | Up to 8 recommendation filter IDs, comma-separated or as an array.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Usually 30 products on the first page and 20 after that;…  |
| `category_id` | string |  | A top-level category ID.  |

## Details

This endpoint provides cross-border product recommendations from 1688, returning product details, shop attributes, buyer metrics, and repurchase rates. Inputs accept a category ID, destination region code, recommendation filters, and a pagination token. Each response yields up to 30 items per page.

### Use cases

- Track high-volume cross-border trade items across specific destination markets.
- Identify wholesale suppliers offering competitive minimum order quantities.
- Monitor repurchase rates and cart additions for product demand analysis.
- Filter recommended catalog offerings by regional destination codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/crossborder-recommend-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A top-level category ID. |
| `filters` | string | No | Up to 8 recommendation filter IDs, comma-separated or as an array. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Usually 30 products on the first page and 20 after that; each page counts as one call. |
| `site` | string | No | Destination code: keep products the cross-border channel recommends for one country or region. 230143675 Vietnam, 230143681 South Korea, 230143685 Japan, 230143688 Thailand, 230143696 Indonesia, 230143682 Kazakhstan, 230143694 Brazil, 230143690 Mexico, 230143679 Taiwan, 230143689 Hong Kong. Leave it out for recommendations across all destinations. Some destinations have few recommendations or none. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "crossborder_recommend_products",
  "count": 30,
  "next_page_token": "pt1.TMKtGwml4P7C2j7r7Jb2cs5MR3u5L0Gp9rjeuhRJWPo9B30Qh9C0XLV47OHzYmh0zz7jcOu468NjMi5c5evRMFxJA4u5yzvslqci4EsboIgUPE8MYu_SUykEEAI-zfMX_KcRr1ux9YvKfwLMgUd3wuFRh...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "buyer_count": 0,
      "cart_add_count": 7,
      "collected_at": "2026-12-27T14:46:03+00:00",
      "currency": "CNY",
      "free_shipping": false,
      "id": "533037655348",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/3115954239_1115032297.jpg"
      ],
      "min_order_quantity": 2,
      "platform": "1688",
      "price": 2,
      "rank": 1,
      "sales_count": 1270,
      "seller_login_id": "yklehuo",
      "shop_name": "永康市悦活家居用品有限公司",
      "shop_url": "https://yklehuo.1688.com",
      "title": "乐活时光多功能s型多层裤架子铁艺衣柜收纳挂衣架加粗家用衣架",
      "url": "https://detail.1688.com/offer/533037655348.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque token string to provide as page_token in the subsequent request. |
| `pagination.has_more` | Boolean indicator showing whether additional result pages exist. |
| `results[].id` | Unique product identifier on the platform. |
| `results[].title` | Product title as displayed on the marketplace listing. |
| `results[].price` | Wholesale unit price denominated in CNY. |
| `results[].min_order_quantity` | Minimum unit count required to place an order. |
| `results[].repurchase_rate` | Percentage of buyers who order again, expressed on a scale from 0 to 100. |
| `results[].shop_name` | Registered business name of the seller. |
| `results[].cart_add_count` | Total count of times buyers added this listing to their cart. |

### Notes

- Omit page_token on the initial call, then pass the returned next_page_token directly with identical parameters to retrieve subsequent pages.
- The initial page contains up to 30 items, while subsequent pages return up to 20 items.
- Destination codes limit results to specific geographic export channels, though some destinations may return zero items.
- The filters parameter accepts up to 8 comma-separated or array-formatted filter IDs.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/crossborder-recommend-products.json`](../../../catalog/models/1688/crossborder-recommend-products.json) · Store page: https://www.sandbase.ai/model/1688/crossborder-recommend-products
