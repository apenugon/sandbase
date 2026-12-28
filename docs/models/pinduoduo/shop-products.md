# Pinduoduo Shop Store Products API: pricing, parameters and code examples

`pinduoduo/shop-products` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fshop-products#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

Lists products on sale from a specific Pinduoduo shop using its shop ID or store URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fshop-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fshop-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/shop-products", "shop_id": "815566846"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/shop-products', {'shop_id': '815566846'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/shop-products", {
  "shop_id": "815566846"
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
	result, err := c.Run(ctx, "pinduoduo/shop-products", sandbase.Params{
		"shop_id": "815566846",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/shop-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | string | yes | The shop to read: its shop ID (mall_id, a digit string such as 815566846, the shop_id on live_ranking rows) or a shop link carrying mall_id. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page; each page counts as one call.  |

## Details

This endpoint returns items on sale within a designated Pinduoduo store, yielding roughly 20 products per page. It requires a shop ID or store link containing a mall_id parameter. Returned fields include product identifiers, titles, image links, sales labels, and tier-specific prices in CNY.

### Use cases

- Monitor inventory and catalog changes for a designated Pinduoduo seller.
- Compare single-buy prices against group-buy promotional tiers across a merchant's store.
- Extract product identifiers to feed downstream detail and review queries.
- Track position rankings and visible sales volume labels across merchant storefronts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/shop-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "815566846"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | The shop to read: its shop ID (mall_id, a digit string such as 815566846, the shop_id on live_ranking rows) or a shop link carrying mall_id. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_products",
  "count": 20,
  "next_page_token": "pt1.75tTN28U7AcYi6AnIm1srf3vK2gf7-to5v4P0eJAcO5wiD4NvWb9vM_uAaXsTyTu5WrjwjD5yQ-N3N5ywp7tMrUPwInMWhpfmheIsmbnxqskPhMZS3-KRW5B36HV1Edkm_plKnMiwe8Rv7Fx8aiHzmZXD...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:43:06+00:00",
      "currency": "CNY",
      "display_sales_count": 10,
      "display_sales_count_estimated": false,
      "id": "1013430702990",
      "image_urls": [
        "https://img.pddpic.com/mms-goods-image/2026-10-07/6570275e-e9f9-482f-9153-0a6e60bf0f88.jpeg"
      ],
      "original_price": 121.99,
      "platform": "pinduoduo",
      "price": 49.99,
      "rank": 1,
      "sales_count_label": "10",
      "shop_id": "815566846",
      "single_buy_price": 120.99,
      "title": "100%羊毛护膝保暖棉裤男女加绒加厚冬季填充女士底裤秋裤",
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1013430702990"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier of the product. |
| `results[].title` | The full title of the listed product. |
| `results[].url` | The web URL pointing to the product's mobile storefront page. |
| `results[].original_price` | The struck-through reference list price before discounts. |
| `results[].sales_count_label` | The raw sales count string displayed on the platform, often representing store-wide figures. |
| `results[].rank` | The continuous display position order of the product within the shop's catalog. |
| `results[].image_urls[]` | Direct URLs to images representing the product. |
| `next_page_token` | Opaque cursor string to pass into subsequent calls as page_token. |

### Notes

- The shop_id parameter accepts either a numeric mall_id string or a store URL containing a mall_id.
- Each page yields about 20 products, and the rank field continues counting sequentially across pages.
- Shops with no public product listings return an empty results list.
- Pagination requires passing next_page_token into page_token while leaving all other parameters unchanged.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/shop-products.json`](../../../catalog/models/pinduoduo/shop-products.json) · Store page: https://www.sandbase.ai/model/pinduoduo/shop-products
