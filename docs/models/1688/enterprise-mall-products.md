# 1688 Enterprise Procurement Mall Products API: pricing, parameters and code examples

`1688/enterprise-mall-products` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fenterprise-mall-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List products from the 1688 enterprise procurement mall for a specific category or across all categories.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fenterprise-mall-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fenterprise-mall-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/enterprise-mall-products"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/enterprise-mall-products', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/enterprise-mall-products", {});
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
	result, err := c.Run(ctx, "1688/enterprise-mall-products", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/enterprise-mall-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page; each page counts as one call.  |
| `category_name` | string |  | A level-1 category name of the enterprise mall (the name on enterprise_mall_categories, in Chinese); leave it out for all.  |

## Details

This endpoint returns items listed in the 1688 enterprise procurement mall, including product titles, prices in CNY, sales volumes, and image links. Queries accept an optional category name in Chinese and return up to 20 results per page.

### Use cases

- Track product rankings and sales figures across enterprise categories.
- Monitor wholesale product price points and active service guarantees.
- Extract product images and catalog titles for inventory analysis.
- Identify items tagged as direct-sale or high-interest by buyers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/enterprise-mall-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_name` | string | No | A level-1 category name of the enterprise mall (the name on enterprise_mall_categories, in Chinese); leave it out for all. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "enterprise_mall_products",
  "count": 20,
  "next_page_token": "pt1.6yc4I8Gb-AFujXEWPH3oVh_S1F1D0D_x7ffJmBxF8RzewkYrxAOEncOSw_fv-S3lHMLNU6jaz6hBiJ4YayqNJme1kYZ2Inty34OBdp3vfoQzk-RgBJC4W0XOSidcNSjotUSnartFjFRm15epGgFjyymLz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:46:12+00:00",
      "currency": "CNY",
      "id": "997682878971",
      "image_urls": [
        "https://cbu01.alicdn.com/img/ibank/O1CN011psj7Y1Xb1jjcCJHm_!!4140552941-0-cib.jpg"
      ],
      "platform": "1688",
      "price": 12,
      "rank": 1,
      "sales_count": 102807,
      "sales_count_label": "10w+",
      "service_tags": [
        "品质优选"
      ],
      "tags": [
        "自营"
      ],
      "title": "利达妮浴室拖鞋女士新款卫生间速干防滑漏水居家居洗澡凉拖鞋男士",
      "url": "https://detail.1688.com/offer/997682878971.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on 1688. |
| `results[].title` | Title of the product. |
| `results[].price` | Product price in Chinese Yuan (CNY). |
| `results[].sales_count` | Recorded sales count as an integer. |
| `results[].rank` | Display position ranking of the product on the list. |
| `results[].image_urls[]` | URL link to a product image. |
| `results[].service_tags[]` | Service guarantee labels provided for the item. |
| `results[].url` | Direct link to the product listing page on 1688. |
| `next_page_token` | Cursor token used to request the next page of results. |

### Notes

- Set category_name to a valid level-1 category name in Chinese, or leave it empty to query all categories.
- Each response contains up to 20 items per page.
- To retrieve the next page, pass the value of next_page_token into page_token without altering other parameters.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/enterprise-mall-products.json`](../../../catalog/models/1688/enterprise-mall-products.json) · Store page: https://www.sandbase.ai/model/1688/enterprise-mall-products
