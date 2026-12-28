# 1688 Flash Sample Offers API: pricing, parameters and code examples

`1688/flash-sample-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fflash-sample-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List 1688 flash sample product deals with pricing, inventory levels, sale timeframes, and factory rankings using an optional pagination token.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fflash-sample-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fflash-sample-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/flash-sample-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/flash-sample-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/flash-sample-products", {});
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
	result, err := c.Run(ctx, "1688/flash-sample-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/flash-sample-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 offers per page; each page counts as one call.  |

## Details

This endpoint returns active flash sample offers from 1688, including promotional and original prices in Chinese Yuan (CNY), sale stock counts, and historical buyer metrics. Each response includes up to 10 offers per page along with store ranking metadata. Omit the pagination parameter for the initial query, then pass back the cursor token to browse subsequent pages.

### Use cases

- Track discounted sample inventory across factory suppliers on 1688.
- Monitor start and end windows for promotional factory sales.
- Analyze historical 90-day and one-year product sales trends for wholesale merchandise.
- Identify top-ranked supplier offerings based on store sales rank and buyer repeat rates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/flash-sample-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 offers per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "flash_sample_products",
  "count": 10,
  "next_page_token": "pt1.avv6pXwRnpHSaqGIrGHTRibHJDaw0svjE-BLjzECXDsqKq7Noi6bowGOvKdEh-AZW3nqdX2crI7sYCCnEp9jmU4GLt5VXXenrTOUXQx8QrY6k7MLzqXz1QCJa0DhXMvrmThDjD2HmFMe_KTVwFiV5m0fW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "bookmark_1y_count": 2,
      "cart_add_1y_count": 9,
      "collected_at": "2026-12-27T14:46:19+00:00",
      "currency": "CNY",
      "discount_label": "9折",
      "factory_member_id": "b2b-333660055984d25",
      "highlight_tags": [
        "好评率100%"
      ],
      "id": "1016598031338",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01fRQU2q1G04WJDp9Vq_!!3336600559-0-cib.jpg"
      ],
      "min_order_quantity": 120,
      "original_price": 11,
      "platform": "1688",
      "price": 9.9,
      "rank": 1,
      "repeat_buyer_180d_count": 0,
      "sale_ends_at": "2026-12-31T01:59:00+00:00",
      "sale_starts_at": "2026-12-01T02:00:00+00:00",
      "sale_stock_count": 60,
      "sale_stock_left_count": 60,
      "sales_1y_count": 2,
      "sales_90d_count": 0,
      "service_tags": [
        "退货包运费"
      ],
      "shop_sales_rank": 615,
      "short_title": "挂脖便携直播防抖支架",
      "title": "厂家直供手机支架便携户外运动自拍直播追剧固定胸前防抖挂脖支架",
      "url": "https://detail.1688.com/offer/1016598031338.html",
      "want_1y_count": 11
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the sample offer. |
| `results[].price` | The discounted promotional price in Chinese Yuan (CNY). |
| `results[].original_price` | The standard price before discounts in Chinese Yuan (CNY). |
| `results[].sale_stock_left_count` | The remaining quantity of stock allocated for the flash promotion. |
| `results[].sale_ends_at` | The timestamp indicating when the flash promotion window closes. |
| `results[].sales_90d_count` | The total units sold over the previous 90 days. |
| `results[].shop_sales_rank` | The sales ranking of the selling factory or store. |
| `next_page_token` | The cursor string to provide in subsequent requests to retrieve the next page. |

### Notes

- Each page returns up to 10 sample offers.
- All monetary amounts are denominated in Chinese Yuan (CNY).
- To fetch the next set of results, pass next_page_token into the page_token parameter without changing other parameters.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/flash-sample-products.json`](../../../catalog/models/1688/flash-sample-products.json) · Store page: https://www.sandbase.ai/model/1688/flash-sample-products
