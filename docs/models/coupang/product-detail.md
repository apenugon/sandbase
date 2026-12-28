# Coupang Product Details and Price History API: pricing, parameters and code examples

`coupang/product-detail` · data API · Coupang · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coupang.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coupang%2Fproduct-detail#inspect)

**Price:** $0.003666 per run in this example (actual price may vary) · **Modes:** sync

Look up listing details, stock status, seller data, and historical price records for a Coupang Korea item using a URL or item identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003666 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003666)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupang/product-detail", "product_id": "https://www.coupang.com/vp/products/6715674951?itemId=29192683551"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coupang/product-detail', {'product_id': 'https://www.coupang.com/vp/products/6715674951?itemId=29192683551'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coupang/product-detail", {
  "product_id": "https://www.coupang.com/vp/products/6715674951?itemId=29192683551"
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
	result, err := c.Run(ctx, "coupang/product-detail", sandbase.Params{
		"product_id": "https://www.coupang.com/vp/products/6715674951?itemId=29192683551",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coupang/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string |  | Item number that goes with product_id; leave it out when you pass a link.  |
| `product_id` | string | yes | Product number on Coupang Korea with item_id, or the product's coupang.com link that has itemId in it. category_products and ranking return both numbers.  |

## Details

This endpoint returns listing metadata, stock availability, ratings, and price records for products on Coupang Korea. It provides metrics such as three-week average prices, all-time price extremes, and Rocket delivery status. You can query the item using a full Coupang product URL or a combination of product_id and item_id.

### Use cases

- Track listing prices against historical highs and lows.
- Monitor inventory availability and stock statuses across marketplace sellers.
- Analyze customer feedback using review counts and star ratings.
- Verify whether specific items qualify for Coupang Rocket delivery.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coupang/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "https://www.coupang.com/vp/products/6715674951?itemId=29192683551"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Product number on Coupang Korea with item_id, or the product's coupang.com link that has itemId in it. category_products and ranking return both numbers. |
| `item_id` | string | No | Item number that goes with product_id; leave it out when you pass a link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "coupang",
  "results": {
    "all_time_high": 149000,
    "all_time_low": 66240,
    "availability": "https://schema.org/InStock",
    "average_diff_pct": -40,
    "average_price_3_weeks": 112081,
    "categories": [
      {
        "category_id": "185569",
        "name": "주방용품"
      }
    ],
    "collected_at": "2026-12-27T08:38:10+00:00",
    "currency": "KRW",
    "image_url": "https://thumbnail.coupangcdn.com/thumbnails/remote/230x230ex/image/retail/images/bc23955d-ca40-4141-97cb-f437504e7baf6004178044437089792.png",
    "is_all_time_low": true,
    "is_rocket": true,
    "item_id": "29192683551",
    "last_price_change": "12월 26일(−16,560원)",
    "observed_date": "12/26",
    "platform": "coupang",
    "price": 66240,
    "price_summary": "관측 기간 중 가장 낮은 가격 · 3주 평균보다 40% 저렴",
    "product_id": "6715674951",
    "rating": 4.5,
    "rating_scale": 5,
    "review_count": 53828,
    "reward_points": 3312,
    "seller": "쿠팡",
    "shipping_label": "로켓배송",
    "stock_status": "in_stock",
    "title": "프로그 라텍스 컴포트 고무장갑, 베이비핑크, 중(M), 75세트",
    "unit_price_text": "1세트당 883원",
    "url": "https://www.coupang.com/vp/products/6715674951?itemId=29192683551&vendorItemId=96113464285",
    "vendor_item_id": "96113464285"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Title of the item as displayed on the product page. |
| `results.price` | Current listing price in South Korean Won. |
| `results.all_time_low` | Lowest recorded price observed for the item. |
| `results.average_price_3_weeks` | Average price calculated over the preceding three weeks. |
| `results.stock_status` | Current inventory availability state of the item. |
| `results.seller` | Name of the merchant fulfilling the order. |
| `results.rating` | Average review score on a 5-point scale. |
| `results.review_count` | Total count of reviews left for the item. |
| `results.is_rocket` | Indicates whether the item ships via Coupang Rocket delivery. |
| `results.categories[].name` | Name of an assigned product category. |

### Notes

- You can supply either a full coupang.com link with an itemId parameter in product_id, or provide product_id and item_id as separate values.
- When a URL is provided in the product_id field, leave item_id empty.
- Monetary values are reported in South Korean Won (KRW).

### Pricing

$0.003666 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coupang/product-detail.json`](../../../catalog/models/coupang/product-detail.json) · Store page: https://www.sandbase.ai/model/coupang/product-detail
