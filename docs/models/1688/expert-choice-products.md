# 1688 Expert Choice Products API: pricing, parameters and code examples

`1688/expert-choice-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fexpert-choice-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List curated expert choice products from 1688 by category or overall channel selection. Supports filtering by brand, shipping conditions, and factory status, alongside multiple sort orders.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fexpert-choice-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fexpert-choice-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/expert-choice-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/expert-choice-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/expert-choice-products", {});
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
	result, err := c.Run(ctx, "1688/expert-choice-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/expert-choice-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order: default (used when left out), sales_desc, price_asc or price_desc. Without category_id only default works; anything else is rejected.  |
| `filters` | string |  | Any of brand, free_shipping, fast_delivery_48h and super_factory, comma-separated or as an array; all given must hold.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 products per page; each page counts as one call.  |
| `category_id` | string |  | A category ID from expert_choice_categories: level 1 gives that category's picks, level 2 a subcategory; leave it out for the channel's picks.  |

## Details

This endpoint returns 1688 expert choice products with pricing in Chinese Yuan, sales metrics, and shipping attributes. It accepts an optional category identifier to focus on specific product groups or subcategories. Results paginate at 10 items per page using continuation tokens.

### Use cases

- Track top-ranked expert selection merchandise across 1688 wholesale categories.
- Identify competitive supplier pricing and sales volumes for manufacturing products.
- Filter wholesale inventory by fast shipping and super factory criteria for sourcing pipelines.
- Monitor active wholesale promotions, tags, and service guarantees for selected goods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/expert-choice-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A category ID from expert_choice_categories: level 1 gives that category's picks, level 2 a subcategory; leave it out for the channel's picks. |
| `filters` | string | No | Any of brand, free_shipping, fast_delivery_48h and super_factory, comma-separated or as an array; all given must hold. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 products per page; each page counts as one call. |
| `sort` | string | No | Sort order: default (used when left out), sales_desc, price_asc or price_desc. Without category_id only default works; anything else is rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "expert_choice_products",
  "count": 10,
  "next_page_token": "pt1.4BkqvGXZFK2OXghJwyiZnXm8IJuB1B1C5Nf0B3BDOUQvsz5vqcqKqdnXYW2_e1Nvh1rlXKzfGr1j-6wCSCzePEXw7av4gTdmkA9vES_unqq5e9BsHsvyeOvGg5ehyFlHr_LB3wTCnD5FonVBcxWRWTwQd...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:08+00:00",
      "currency": "CNY",
      "free_shipping": true,
      "id": "741679516383",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN01MxZeCN1SZaO7HiCip_!!2216544852261-0-cib.jpg"
      ],
      "is_fast_delivery": true,
      "is_super_factory": false,
      "platform": "1688",
      "price": 0.24,
      "price_type_label": "新人价",
      "promotion_tags": [
        "首单减1元且免运费"
      ],
      "rank": 1,
      "sales_count": 70096,
      "sales_count_label": "售7万+条",
      "selling_points": [
        "100+同行正在看"
      ],
      "service_tags": [
        "24小时发货"
      ],
      "shop_name": "义乌市良知工艺品有限公司",
      "title": "8cm拉圈流苏细线穗子中国结汽车挂件手把绳吊穗钥匙扣汽车书签穗",
      "url": "https://detail.1688.com/offer/741679516383.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque continuation string passed into subsequent requests to retrieve the next page. |
| `results[].id` | Unique product offer identifier on 1688. |
| `results[].title` | Full listing title of the product item. |
| `results[].price` | Unit price of the item listed in Chinese Yuan (CNY). |
| `results[].sales_count` | Recorded number of sales units for the listing. |
| `results[].free_shipping` | Flag indicating whether free shipping applies to the product. |
| `results[].is_super_factory` | Flag indicating if the listing comes from a verified super factory seller. |
| `results[].shop_name` | Name of the merchant or manufacturer operating the shop. |
| `results[].service_tags[]` | List of service fulfillment guarantees provided by the seller. |

### Notes

- Sorting parameters other than default require category_id; supplying a sort order without a category causes an error.
- Pass next_page_token back as the page_token parameter to obtain the next batch of 10 items while keeping other parameters identical.
- The filters parameter accepts brand, free_shipping, fast_delivery_48h, and super_factory as an array or comma-separated string, and all conditions must match.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/expert-choice-products.json`](../../../catalog/models/1688/expert-choice-products.json) · Store page: https://www.sandbase.ai/model/1688/expert-choice-products
