# 1688 Strict Selection Products API: pricing, parameters and code examples

`1688/strict-selection-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fstrict-selection-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List curated strict selection products on 1688 for a designated top-level category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fstrict-selection-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fstrict-selection-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/strict-selection-products", "category_id": "10165"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/strict-selection-products', {'category_id': '10165'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/strict-selection-products", {
  "category_id": "10165"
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
	result, err := c.Run(ctx, "1688/strict-selection-products", sandbase.Params{
		"category_id": "10165",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/strict-selection-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 50 products per page; each page counts as one call.  |
| `category_id` | string | yes | A top-level category ID from strict_selection_categories, such as 10165.  |

## Details

This endpoint returns 1688 strict selection goods for a specified category ID, returning 50 listings per response. Each listing includes title, price in CNY, sales numbers, seller location, and service tags. Querying subsequent pages requires passing the previous response token back into the request.

### Use cases

- Track top-ranked wholesale items within a specific category on 1688.
- Monitor listing prices and sales volume across vetted supplier inventory.
- Evaluate seller fulfillment commitments such as dispatch windows and return terms.
- Collect product titles and primary image URLs for catalog analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/strict-selection-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "10165"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A top-level category ID from strict_selection_categories, such as 10165. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 50 products per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "strict_selection_products",
  "count": 50,
  "next_page_token": "pt1.f4wJZPQobIPQRL_YG7NaBR2t_B-5lWy-NuYc2lEFhfCMiLfSXz2fBkceiRjxXr2-M25iRNmfqo87H_8n3ncaLFbzmHVBooZ3-3z8ryZ1W_le98_XOGan0o4t4pE_CcRVk9Vt6U_AYdcXL4U4hQoWgE2WJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:20+00:00",
      "currency": "CNY",
      "id": "624466891352",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/18829498812_990794761.jpg"
      ],
      "is_hot": false,
      "location": "浙江义乌",
      "platform": "1688",
      "price": 22,
      "rank": 1,
      "sales_count": 11057,
      "service_tags": [
        "退货包运费"
      ],
      "short_title": "修身免烫商务弹力衬衣",
      "title": "弹力衬衫 男长袖商务修身正装职业衬衣抗皱免烫纯色工装寸衣",
      "unit": "件",
      "url": "https://detail.1688.com/offer/624466891352.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numerical identifier for the product listing. |
| `results[].title` | The full title of the product listing. |
| `results[].price` | The item price denominated in Chinese Yuan (CNY). |
| `results[].sales_count` | The total count of units sold. |
| `results[].rank` | The placement rank of the item within the selection category. |
| `results[].location` | The geographical location of the supplier. |
| `results[].service_tags[]` | Seller service guarantees, such as return policies and shipping timelines. |
| `next_page_token` | The cursor token to query the next set of results. |

### Notes

- Input category_id must be a valid top-level category identifier from strict selection categories.
- Omit page_token on the initial request, then submit next_page_token unchanged to fetch the next page.
- Each page contains up to 50 product records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/strict-selection-products.json`](../../../catalog/models/1688/strict-selection-products.json) · Store page: https://www.sandbase.ai/model/1688/strict-selection-products
