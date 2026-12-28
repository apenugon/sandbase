# Weidian Shop Products API: pricing, parameters and code examples

`weidian/shop-products` · data API · Weidian · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weidian.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weidian%2Fshop-products#inspect)

**Price:** $0.012063 per run in this example (actual price may vary) · **Modes:** sync

List items available in a specific Weidian storefront using a shop ID or store URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weidian%2Fshop-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weidian%2Fshop-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weidian/shop-products", "shop_id": "1291401858"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weidian/shop-products', {'shop_id': '1291401858'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weidian/shop-products", {
  "shop_id": "1291401858"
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
	result, err := c.Run(ctx, "weidian/shop-products", sandbase.Params{
		"shop_id": "1291401858",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weidian/shop-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `order` | string |  | Direction of the shop's own order: desc (default) or asc.  |
| `shop_id` | string | yes | Shop number, such as 1291401858, or the shop's weidian.com link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

Retrieve items currently on sale in a Weidian shop using the shop number or store link. Each response yields up to 20 items along with pricing, units sold, stock numbers, and timestamps. Subsequent pages are accessed by providing the pagination token from the prior response.

### Use cases

- Track inventory levels and remaining stock across a vendor storefront.
- Monitor catalog pricing and total sales volume for specific Weidian sellers.
- Collect merchandise listings from competitor storefronts for market analysis.
- Detect newly added goods in a merchant inventory over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weidian/shop-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "1291401858"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | Shop number, such as 1291401858, or the shop's weidian.com link. |
| `order` | string | No | Direction of the shop's own order: desc (default) or asc. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_products",
  "count": 20,
  "next_page_token": "pt1.enJ_oM-DrSrQABSsSFtokxrTYowpR3l9vuvQk4X25RlNwWARBWREIAE_7CfYbT06eY4KjHRStPHk2phXjCnRfGcoFytnVrKhSCeQnr5BEYalPsz5dguYdNauKEnIAEKndmBERmfG4u_HXefTPak1jIude...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "weidian",
  "results": [
    {
      "collected_at": "2026-12-27T16:47:04+08:00",
      "created_at": "2026-11-03T12:50:10+08:00",
      "currency": "CNY",
      "image_url": "https://si.geilicdn.com/wdseller1291401858-1a4800000191077ef49f0a23037f_1182_1182.jpg",
      "in_stock": true,
      "item_id": "2586205997",
      "original_price": 25,
      "platform": "weidian",
      "price": 15,
      "rank": 1,
      "shop_id": "1291401858",
      "sold_count": 7186,
      "stock": 731,
      "title": "（一提包邮）超厚超厚 芮美佳加厚全棉一次性洗脸巾/洁面巾/美容巾/卸妆 抽取式棉柔巾 秒杀某棉时代",
      "url": "https://weidian.com/item.html?itemID=2586205997"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].item_id` | Unique identifier of the product listing. |
| `results[].title` | Display title of the product. |
| `results[].price` | Current listing price in the shop currency. |
| `results[].original_price` | Original listed price before discounts. |
| `results[].sold_count` | Total quantity of units sold. |
| `results[].stock` | Number of units currently in stock. |
| `results[].created_at` | Timestamp indicating when the listing was first added. |
| `next_page_token` | Pagination token required to access the subsequent page. |

### Notes

- Accepts a numerical shop identifier or a full weidian.com shop link in shop_id.
- Returns 20 items per page; provide next_page_token as page_token to retrieve the subsequent page.
- The next_page_token key is omitted on the final page of listings.
- Results can be sorted using the order parameter set to desc or asc.

### Pricing

$0.012063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weidian/shop-products.json`](../../../catalog/models/weidian/shop-products.json) · Store page: https://www.sandbase.ai/model/weidian/shop-products
