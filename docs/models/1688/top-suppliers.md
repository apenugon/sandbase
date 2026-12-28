# 1688 Seller Rankings by Category API: pricing, parameters and code examples

`1688/top-suppliers` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Ftop-suppliers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked 1688 sellers sitewide or filtered by category ID along with their seven-day sales volume, order counts, and key products. Filter by second-level category for targeted rankings or top-level category for segment leaders.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ftop-suppliers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ftop-suppliers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/top-suppliers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/top-suppliers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/top-suppliers", {});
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
	result, err := c.Run(ctx, "1688/top-suppliers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/top-suppliers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 sellers per page with a category, 50 on the site-wide…  |
| `category_id` | string |  | A category ID from top_suppliers_categories: a second-level one gives that list, a top-level one the leaders of each list under it; leave it out for the site-wide list.  |

## Details

This endpoint returns ranked supplier lists from 1688 based on sales performance. It accepts an optional category identifier to retrieve niche or broad category leaders, or omits it to provide sitewide rankings. Results include supplier verification statuses, seven-day transaction metrics, response and fulfillment rates, and top-selling product details.

### Use cases

- Identify leading wholesale manufacturers within specific merchandise categories.
- Benchmark supplier fulfillment speeds, response times, and customer repurchase rates.
- Discover high-volume trending products by inspecting top sellers' inventories.
- Screen for verified Super Factory and Strength Merchant suppliers on the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/top-suppliers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A category ID from top_suppliers_categories: a second-level one gives that list, a top-level one the leaders of each list under it; leave it out for the site-wide list. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 sellers per page with a category, 50 on the site-wide list; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_suppliers",
  "count": 50,
  "next_page_token": "pt1.p1iTdWfWRqm3a7_MjL7xyG3iCaHxWsgzn2Br2pL20Iv82GCH0qhUDLcyC6DMZDyGHAaJc_TxxF4AsAM8WFKc3z8baE8Jb_BihAoBlxabeJAZ3gmM8mcS77Y_l_3WUe6C70T5kGkQmU7EYUJAGPHc1fUnU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "buyer_7d_count": 16404,
      "category_ids": [
        "311"
      ],
      "category_names": [
        "童装"
      ],
      "category_rank": 1,
      "collected_at": "2026-12-27T14:45:57+00:00",
      "is_strength_merchant": true,
      "is_super_factory": true,
      "member_id": "b2b-2204524020",
      "membership_labels": [
        "超级工厂"
      ],
      "order_7d_count": 75513,
      "pickup_within_48h_rate": 77,
      "platform": "1688",
      "products": [
        {
          "currency": "CNY",
          "id": "1091147306123",
          "image_url": "https://img.alicdn.com/bao/upload/img/ibank/O1CN01Tt4UQTcYUAG1chua_!!2204524020-0-cib.jpg",
          "price": 109.8,
          "sales_90d_count": 11000,
          "sales_90d_count_estimated": true,
          "sales_90d_count_label": "已售1.1万+件",
          "selling_point": "韩系排骨轻薄羽绒，不压身不跑绒",
          "title": "韩系简约排骨款~冬男女儿童轻暖无压轻薄羽绒服保暖连帽外套",
          "url": "https://detail.1688.com/offer/1091147306123.html"
        }
      ],
      "rank": 1,
      "ranking_id": "ZHUFENG_1037004",
      "ranking_name": "童裤榜",
      "repurchase_rate": 87,
      "response_within_30s_rate": 39,
      "sales_amount_7d": 28857106.68,
      "shop_name": "湖州酷君品牌管理有限公司",
      "supplier_star": 5,
      "trust_pass_years": 13,
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-2204524020"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_name` | The official business or company name of the supplier. |
| `results[].rank` | The numeric position of the supplier in the current ranking list. |
| `results[].sales_amount_7d` | Total gross sales revenue generated by the supplier over the prior seven days in CNY. |
| `results[].order_7d_count` | Total number of completed orders handled by the supplier in the prior seven days. |
| `results[].buyer_7d_count` | Number of unique buyers who transacted with the supplier over the prior seven days. |
| `results[].repurchase_rate` | Percentage of buyers who placed repeat orders with the supplier, from 0 to 100. |
| `results[].pickup_within_48h_rate` | Percentage of shipments dispatched and collected within 48 hours, from 0 to 100. |
| `results[].products[].title` | Title of a representative product offered by the supplier. |
| `results[].products[].price` | Unit price of the listed product in CNY. |
| `next_page_token` | Cursor token to supply in the next query to retrieve subsequent results. |

### Notes

- Supplying a second-level category_id returns 10 sellers per page, while omitting category_id returns a sitewide list of 50 sellers per page.
- A top-level category_id returns the leading suppliers across each subcategory under that branch.
- Pagination requires copying next_page_token into page_token while keeping all other parameters identical.
- Metric rates including repurchase_rate and pickup_within_48h_rate are expressed as whole percentage numbers between 0 and 100.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/top-suppliers.json`](../../../catalog/models/1688/top-suppliers.json) · Store page: https://www.sandbase.ai/model/1688/top-suppliers
