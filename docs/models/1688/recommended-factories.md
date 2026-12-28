# 1688 Recommended Factories by Category API: pricing, parameters and code examples

`1688/recommended-factories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Frecommended-factories#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recommended 1688 factories by category ID or channel home picks with supplier metrics, verification tags, and sample products.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Frecommended-factories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Frecommended-factories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/recommended-factories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/recommended-factories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/recommended-factories", {});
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
	result, err := c.Run(ctx, "1688/recommended-factories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/recommended-factories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order: default (used when left out), response_rate_desc, fulfillment_rate_desc or interested_buyer_count_desc.  |
| `filters` | string |  | Up to 12 filter_id values from recommended_factories_filters, comma-separated or as an array, such as province:3478,area:e; only one per group whose is_exclusive is true.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 factories per page; each page counts as one call.  |
| `category_id` | string |  | A leaf category ID (the last of category_ids on other rows, or a category_id from ranked_factories_categories); leave it out for the channel's home picks.  |

## Details

This endpoint returns 1688 supplier recommendations filtered by category ID or broad channel selections. Each record includes factory metrics such as response rate, fulfillment rate, repurchase rate, facility details, and top products. Users can narrow lists with filter strings and control sorting orders.

### Use cases

- Find verified suppliers specializing in specific product categories on 1688.
- Screen manufacturing partners using fulfillment, response, and repurchase rates.
- Discover top-selling sample products and factory certifications for sourcing analysis.
- Identify high-capacity factories using facility area and employee count data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/recommended-factories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A leaf category ID (the last of category_ids on other rows, or a category_id from ranked_factories_categories); leave it out for the channel's home picks. |
| `filters` | string | No | Up to 12 filter_id values from recommended_factories_filters, comma-separated or as an array, such as province:3478,area:e; only one per group whose is_exclusive is true. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 factories per page; each page counts as one call. |
| `sort` | string | No | Sort order: default (used when left out), response_rate_desc, fulfillment_rate_desc or interested_buyer_count_desc. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recommended_factories",
  "count": 20,
  "next_page_token": "pt1.4qdvjAfhkDDxjwdrQUVZ9lvY3aQyTgHBf3iSQbxxg9QI04tamfuT4jJtxtlNyvpV6HukGz2pplcZCFlmTPt4IeMquJpsk-w7AVIxIYJunc7A4IzVPVIb67j9kqU1H3tFDx-pcS9mQ9HIRUNaejJBCEJvW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "category_ids": [
        "122916002"
      ],
      "collected_at": "2026-12-27T14:45:50+00:00",
      "factory_badge_label": "无牌工厂",
      "fulfillment_rate": 100,
      "hot_product_count": 38,
      "is_strength_merchant": false,
      "is_super_factory": false,
      "location": "镇江市",
      "main_product_names": [
        "车镜"
      ],
      "member_id": "b2b-2217143309740f1f7d",
      "platform": "1688",
      "products": [
        {
          "id": "1065913299921",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01FZpBOP2LoypnrJeF9_!!2217143309740-0-cib.jpg",
          "selling_point": "网红种草",
          "title": "87614/24-F2000适用于ELANTRA 2015-2019 后视镜小灯",
          "url": "https://detail.1688.com/offer/1065913299921.html"
        }
      ],
      "rank": 1,
      "repurchase_rate": 73,
      "response_rate": 78,
      "review_excerpt": "54款加热倒车镜",
      "seller_login_id": "麦格斯车镜",
      "shop_name": "麦格斯汽车零部件江苏有限公司",
      "tags": [
        "ISO 9001认证"
      ],
      "trust_pass_years": 4,
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-2217143309740f1f7d"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].member_id` | The unique identifier for the supplier's account on 1688. |
| `results[].shop_name` | The official business or operating shop name of the factory. |
| `results[].location` | The city or geographic location where the factory operates. |
| `results[].fulfillment_rate` | The supplier's order fulfillment performance percentage ranging from 0 to 100. |
| `results[].repurchase_rate` | The percentage of buyers who place repeat orders with this supplier. |
| `results[].response_rate` | The supplier's inquiry response rate expressed as a percentage from 0 to 100. |
| `results[].trust_pass_years` | The number of years the seller has maintained active TrustPass verification. |
| `results[].products[].id` | The unique listing identifier for a featured factory product. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of factories. |

### Notes

- Each response returns up to 20 factories per page.
- Leave category_id empty to view channel home selections instead of a specific category.
- Pass next_page_token back into page_token while keeping all other parameters identical to fetch subsequent records.
- Up to 12 filter IDs can be supplied, but only one filter ID per exclusive group is allowed.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/recommended-factories.json`](../../../catalog/models/1688/recommended-factories.json) · Store page: https://www.sandbase.ai/model/1688/recommended-factories
