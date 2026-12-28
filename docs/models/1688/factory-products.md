# 1688 Factory Products API: pricing, parameters and code examples

`1688/factory-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Ffactory-products#inspect)

**Price:** $0.007603 per run in this example (actual price may vary) · **Modes:** sync

List product catalog items for a specific 1688 factory or seller using their member ID. Returns prices in CNY, wholesale tiers, order minimums, lead times, and annual sales metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007603 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007603)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ffactory-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ffactory-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/factory-products", "member_id": "b2b-2049233943"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/factory-products', {'member_id': 'b2b-2049233943'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/factory-products", {
  "member_id": "b2b-2049233943"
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
	result, err := c.Run(ctx, "1688/factory-products", sandbase.Params{
		"member_id": "b2b-2049233943",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/factory-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `member_id` | string | yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page; each page counts as one call.  |

## Details

This endpoint retrieves products belonging to a 1688 factory or seller account. It requires the seller's member ID, typically prefixed with b2b-, and supports cursor-based pagination. Results include volume pricing tiers, sales statistics, stock fulfillment days, and engagement indicators.

### Use cases

- Analyze a manufacturer's full catalog to identify their top-selling items.
- Track volume-based price tier structures and minimum order quantities across a supplier's inventory.
- Monitor factory stock lead times and product availability for supply chain planning.
- Evaluate buyer demand by reviewing annual cart additions, bookmarks, and historical order volumes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/factory-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"member_id": "b2b-2049233943"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `member_id` | string | Yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "factory_products",
  "count": 20,
  "next_page_token": "pt1.DxkhssxzE9AO_6y8EbzjdMahpRu854M3oLlE9EWtUSPQmHbAB5Tz5hQV26jec06ulxXuqGg0Lm_UxrWTwv4bGMLBT19HJxM7nmPZX9gwH5-53fShj9zoBMlsaez4yUTyFEgryG8en0TesRP-mvwBo6-7U...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "attribute_tags": [
        "304不锈钢"
      ],
      "bookmark_1y_count": 2973,
      "cart_add_1y_count": 16618,
      "category_ids": [
        "201547801"
      ],
      "collected_at": "2026-12-27T14:45:29+00:00",
      "currency": "CNY",
      "free_shipping": false,
      "hot_sale_tags": [
        "保温杯"
      ],
      "id": "594208233163",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01aDqDnM1ezwnKBMKoj_!!2049233943-0-cib.jpg"
      ],
      "listed_at": "2019-05-13T09:10:56+00:00",
      "min_order_quantity": 1,
      "platform": "1688",
      "price": 7.3,
      "price_tiers": [
        {
          "min_quantity": 1,
          "price": 8.11
        }
      ],
      "rank": 1,
      "sales_1y_count": 598124,
      "sales_count": 598124,
      "seller_member_id": "b2b-2049233943",
      "shop_sales_rank_label": "本店热销排行第1名",
      "short_title": "女士定制智能316保温杯",
      "stock_lead_days": 3,
      "title": "不锈钢保温杯316智能水杯男女士茶水分离高颜值礼品定制杯子批发",
      "unit": "个",
      "url": "https://detail.1688.com/offer/594208233163.html",
      "want_1y_count": 19591
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier for the product listing. |
| `results[].title` | The full title of the product listing. |
| `results[].price` | The baseline price of the item in Chinese Yuan (CNY). |
| `results[].price_tiers[].min_quantity` | The minimum order volume required to qualify for the specified tiered price. |
| `results[].min_order_quantity` | The minimum order quantity required by the seller to place an order. |
| `results[].stock_lead_days` | The estimated number of days needed to prepare and dispatch stock. |
| `results[].sales_1y_count` | The total units sold for this item over the trailing one-year period. |
| `results[].cart_add_1y_count` | The total number of times buyers added the item to their cart over the past year. |
| `next_page_token` | The pagination token required to fetch the subsequent set of products. |

### Notes

- The member_id parameter must be the seller's member ID (typically beginning with b2b-) or extracted from a shop URL query parameter memberId=.
- Responses return up to 20 products per page.
- For subsequent pages, pass the next_page_token value into page_token while keeping the member_id parameter identical.

### Pricing

$0.007603 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/factory-products.json`](../../../catalog/models/1688/factory-products.json) · Store page: https://www.sandbase.ai/model/1688/factory-products
