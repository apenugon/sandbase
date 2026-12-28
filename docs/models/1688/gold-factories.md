# 1688 Gold Manufacturers API: pricing, parameters and code examples

`1688/gold-factories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fgold-factories#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List verified 1688 gold manufacturers and their operating metrics across specific product categories or geographic regions. Filter by top-level category ID and regional location codes to retrieve factory profiles, performance scores, and top products.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fgold-factories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fgold-factories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/gold-factories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/gold-factories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/gold-factories", {});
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
	result, err := c.Run(ctx, "1688/gold-factories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/gold-factories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `filters` | string |  | One province or city: a filter_id from recommended_factories_filters whose group is province or city, such as province:3478. Only one is accepted.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 factories per page; each page counts as one call.  |
| `category_id` | string |  | A top-level category ID from gold_factories_categories; leave it out for all.  |

## Details

This API retrieves directory listings of 1688 gold manufacturers, delivering 20 factory entries per page. Each record includes shop details, operating metrics, operational capacity, performance percentages, and sample catalog items. Requests can target all categories or narrow down to a single category and a single province or city identifier.

### Use cases

- Identify verified suppliers with high fulfillment and repurchase rates for sourcing evaluation.
- Compare factory scale and workforce sizes within specific industrial regions across China.
- Track manufacturer category rankings and badge levels to monitor supplier credibility.
- Extract featured product catalogs and customer engagement counts directly from top-rated manufacturers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/gold-factories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A top-level category ID from gold_factories_categories; leave it out for all. |
| `filters` | string | No | One province or city: a filter_id from recommended_factories_filters whose group is province or city, such as province:3478. Only one is accepted. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 factories per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "gold_factories",
  "count": 20,
  "next_page_token": "pt1.ChpE6rAtrba8MdICmhlUALIpeQtEErN20Q7IJb-s6O7OnFqRRa9vT9ypZY8yOkAmy6GwFFg1U4FLh7IA2R43F_ne3TOYCwVrY4PgpW55WlthbFZd36S9i00Tl6QqQikEczKDzNhCWOFatYgQBXDi19fah...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "category_ids": [
        "201547901"
      ],
      "collected_at": "2026-12-27T14:45:42+00:00",
      "description": "———本公司主营环卫垃圾桶、分类垃圾桶、脚踏垃圾桶、医疗垃圾桶等产品专业销售代加工的公司，拥有完整、科学的质量管理体系。坚持做到诚信、实力和产品质量获得业界的认可。欢迎各界朋友莅临参观、指导和业务洽谈。",
      "employee_count": 32,
      "factory_area_m2": 4179,
      "factory_badge_label": "金牌制造",
      "factory_badge_level_label": "2钻",
      "factory_rankings": [
        {
          "name": "垃圾桶热度榜",
          "rank": 4
        }
      ],
      "fulfillment_rate": 100,
      "gold_manufacturer_brief": "聚焦于垃圾品类的研发与制造，拥有行业核心技术，多个核心专利，日产量达到10万件",
      "hot_product_count": 20,
      "is_strength_merchant": true,
      "is_super_factory": true,
      "location": "台州",
      "main_product_names": [
        "垃圾桶"
      ],
      "member_id": "b2b-2217680321393b052b",
      "platform": "1688",
      "products": [
        {
          "bookmark_30d_count": 2,
          "buyer_30d_count": 5,
          "cart_add_30d_count": 12,
          "id": "783147786105",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01BTjMrj211FUdJuDZP_!!6000000006924-0-cib.jpg",
          "selling_point": "14人收藏",
          "title": "外贸超工20l带内桶垃圾分类垃圾桶带盖脚踩厨房脚踏垃桶家用加厚",
          "url": "https://detail.1688.com/offer/783147786105.html"
        }
      ],
      "rank": 1,
      "repurchase_rate": 51,
      "response_rate": 96,
      "review_excerpt": "62款大号垃圾",
      "seller_login_id": "台州铭山塑业",
      "service_tags": [
        "一件代发"
      ],
      "shop_name": "台州铭山塑业有限公司",
      "third_party_audits": [
        "intertek"
      ],
      "trust_pass_years": 3,
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-2217680321393b052b"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].member_id` | Unique platform identifier for the manufacturer's merchant account. |
| `results[].shop_name` | Official registered business name of the factory shop. |
| `results[].factory_area_m2` | Total operational facility area of the factory measured in square meters. |
| `results[].employee_count` | Number of active personnel employed at the factory facility. |
| `results[].fulfillment_rate` | Order fulfillment performance metric expressed as an integer percentage from 0 to 100. |
| `results[].repurchase_rate` | Buyer repurchase rate for the merchant expressed as an integer percentage from 0 to 100. |
| `results[].products[].id` | Unique product listing identifier for an item produced by the manufacturer. |
| `results[].products[].buyer_30d_count` | Count of distinct buyers who completed an order for the product in the past 30 days. |
| `next_page_token` | Pagination cursor string to provide in subsequent requests to retrieve the next page of results. |

### Notes

- Pagination delivers 20 factories per call; supply the returned next_page_token as page_token in the following request while preserving all other parameters.
- The filters parameter accepts at most one geographic filter string using the group and ID syntax, such as province:3478.
- Leave category_id empty to browse manufacturers across all product categories simultaneously.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/gold-factories.json`](../../../catalog/models/1688/gold-factories.json) · Store page: https://www.sandbase.ai/model/1688/gold-factories
