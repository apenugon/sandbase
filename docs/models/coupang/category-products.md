# Coupang Category Products API: pricing, parameters and code examples

`coupang/category-products` · data API · Coupang · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coupang.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coupang%2Fcategory-products#inspect)

**Price:** $0.044646 per run in this example (actual price may vary) · **Modes:** sync

List products from a top-level category on Coupang Korea by category identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.044646 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.044646)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fcategory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fcategory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupang/category-products", "category_id": "194176"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coupang/category-products', {'category_id': '194176'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coupang/category-products", {
  "category_id": "194176"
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
	result, err := c.Run(ctx, "coupang/category-products", sandbase.Params{
		"category_id": "194176",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coupang/category-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `category_id` | string | yes | Number of a top category of Coupang Korea: 194176 food, 178155 home appliances and digital, 176422 beauty, 115573 household goods, 115574 pet supplies, 185569 kitchenware.  |

## Details

This endpoint returns products listed under a selected Coupang Korea department, including prices in South Korean won, discount rates, product ratings, and all-time low price indicators. Calls require a top category ID and support cursor-based pagination via page tokens.

### Use cases

- Track category rank changes for top-selling products across Korean retail departments.
- Filter for items marked as all-time low prices to detect major promotional drops.
- Aggregate average discount percentages and rating distributions across product categories.
- Monitor stock alerts by checking the almost sold out status of high-ranking items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coupang/category-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "194176"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | Number of a top category of Coupang Korea: 194176 food, 178155 home appliances and digital, 176422 beauty, 115573 household goods, 115574 pet supplies, 185569 kitchenware. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_products",
  "count": 32,
  "next_page_token": "pt1.nI_05qYfghkLZdiGGpDosmAyD5VveaK2P4KO7qKF0F9P9ZojF9fdq3ekSeSiaG1n2sN8-O0rw1P573oA_U6LBu8AS0_Yy-yLNeLY9HxAVdAfMg6bO2veFh0vQ51G4xowtMEKswad0BotJsZdEMih9NNNp...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "coupang",
  "results": [
    {
      "collected_at": "2026-12-27T08:38:08+00:00",
      "currency": "KRW",
      "discount_pct": 18,
      "has_discount": false,
      "image_url": "https://thumbnail.coupangcdn.com/thumbnails/remote/300x300ex/image/retail/images/6555d4dd-9782-4b7e-b62e-63bdbd4f89973229036157702781090.jpg",
      "is_all_time_low": true,
      "is_almost_sold_out": false,
      "item_id": "29609009980",
      "platform": "coupang",
      "price": 136800,
      "product_id": "1261099141",
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "title": "서울우유 생크림, 500ml, 24팩",
      "url": "https://www.coupang.com/vp/products/1261099141?itemId=29609009980&vendorItemId=96511762781",
      "vendor_item_id": "96511762781"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].product_id` | Unique Coupang identifier for the catalog product. |
| `results[].title` | Name of the product in Korean. |
| `results[].rank` | Ranking position of the item within the category. |
| `results[].price` | Current listing price in South Korean won. |
| `results[].discount_pct` | Discount percentage applied to the original price. |
| `results[].is_all_time_low` | True if the current price matches the lowest recorded price. |
| `results[].rating` | Average user rating out of the value indicated in rating scale. |
| `results[].is_almost_sold_out` | True if Coupang marks the item inventory as running low. |
| `next_page_token` | Pagination token to provide in the subsequent request to fetch the next set of results. |

### Notes

- Supported top categories include 194176 (food), 178155 (home appliances and digital), 176422 (beauty), 115573 (household goods), 115574 (pet supplies), and 185569 (kitchenware).
- Each page returns approximately 32 items.
- Omit page_token for the first request, then pass the returned next_page_token as page_token to fetch subsequent items while keeping category_id identical.
- When the last page is reached, next_page_token is omitted and pagination.has_more is false.

### Pricing

$0.044646 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coupang/category-products.json`](../../../catalog/models/coupang/category-products.json) · Store page: https://www.sandbase.ai/model/coupang/category-products
