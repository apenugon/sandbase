# Kuaishou Shop Product Details API: pricing, parameters and code examples

`kuaishou/product-detail` · data API · Kuaishou · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kuaishou.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kuaishou%2Fproduct-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get product details from a Kuaishou shop using a product ID or product page link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kuaishou%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kuaishou/product-detail", "product_id": "3853620558032"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kuaishou/product-detail', {'product_id': '3853620558032'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kuaishou/product-detail", {
  "product_id": "3853620558032"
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
	result, err := c.Run(ctx, "kuaishou/product-detail", sandbase.Params{
		"product_id": "3853620558032",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kuaishou/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | Kuaishou shop product ID, such as 3853620558032 (the product_id of a shopping_rank product row), or the product's app.kwaixiaodian.com link. A product that does not exist or was removed returns an empty result.  |

## Details

Returns item details including current price, estimated sales, review volume, sample customer feedback quotes, and merchant information. It accepts either a numeric product ID or a Kuaishou shop URL. Nonexistent or unavailable items return an empty result.

### Use cases

- Track sales numbers and listed prices for specific e-commerce listings.
- Inspect sample customer review quotes to monitor buyer sentiment.
- Evaluate seller metrics such as shop score, review volume, and follower counts.
- Check product availability and title changes across seller inventories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kuaishou/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "3853620558032"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Kuaishou shop product ID, such as 3853620558032 (the product_id of a shopping_rank product row), or the product's app.kwaixiaodian.com link. A product that does not exist or was removed returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "kuaishou",
  "results": {
    "collected_at": "2026-12-27T14:53:27+00:00",
    "currency": "CNY",
    "image_url": "https://p66-ec.becukwai.com/bs2/image-kwaishop-product/ITEM_IMAGE-1724232032-9ce661b3bad94eaf8102fc76b68ed477.jpg?x-oss-process=image/format,webp",
    "original_price": 39.9,
    "platform": "kuaishou",
    "price": 39.9,
    "product_id": "3853620558032",
    "review_count": 2376000,
    "review_count_estimated": true,
    "review_quotes": [
      {
        "id": "13018769050",
        "text": "商品刚刚收到与描述相符，物流很快服务态度很好，商品质量非常好，价格不贵值得购买"
      }
    ],
    "seller_id": "1724232032",
    "selling_points": [
      "237.6万人给出了评价"
    ],
    "shop_follower_count_label": "31.2万",
    "shop_logo_url": "https://p66.a.yximgs.com/uhead/AB/2023/02/01/15/BMjAyMzAyMDExNTU5MDFfMTcyNDIzMjAzMl8yX2hkMjc0Xzg3NQ==_s.jpg",
    "shop_name": "大嘴鳄旗舰店",
    "shop_score": 4.92,
    "shop_score_level": "优秀",
    "shop_sold_count_label": "1566.1万",
    "shop_url": "https://app.kwaixiaodian.com/page/kwaishop-c-shop-detail?sellerId=1724232032",
    "sold_count": 2376000,
    "sold_count_estimated": true,
    "title": "【爆品】大嘴鳄脆皮爆汁火山石烤肠40根早餐夜宵年货囤货装",
    "url": "https://app.kwaixiaodian.com/merchant/shop/detail?id=3853620558032"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.product_id` | Identifier of the shop product. |
| `results.title` | Full title of the product listing. |
| `results.price` | Current listed price of the item in the specified currency. |
| `results.sold_count` | Number of units recorded as sold. |
| `results.sold_count_estimated` | True if the platform rounded the sold count value. |
| `results.review_count` | Total count of reviews on the listing. |
| `results.review_quotes[].text` | Short customer review excerpt displayed on the listing. |
| `results.shop_name` | Display name of the merchant store. |
| `results.shop_score` | Overall performance rating score of the store. |

### Notes

- Accepts either a raw numeric product ID or an app.kwaixiaodian.com product URL.
- When counts are large, Kuaishou rounds the figures, setting sold_count_estimated or review_count_estimated to true.
- Does not include individual variant stock numbers or variant-level pricing.
- An invalid or unavailable product returns an empty result.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kuaishou/product-detail.json`](../../../catalog/models/kuaishou/product-detail.json) · Store page: https://www.sandbase.ai/model/kuaishou/product-detail
