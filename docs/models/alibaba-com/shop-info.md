# Alibaba.com Store Details API: pricing, parameters and code examples

`alibaba-com/shop-info` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fshop-info#inspect)

**Price:** $0.001437 per run in this example (actual price may vary) · **Modes:** sync

Look up supplier profiles, factory verification badges, operational performance metrics, and product group trees for an Alibaba.com seller using a store identifier or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001437 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001437)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/shop-info", "shop_id": "gzsaiboro"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/shop-info', {'shop_id': 'gzsaiboro'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/shop-info", {
  "shop_id": "gzsaiboro"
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
	result, err := c.Run(ctx, "alibaba-com/shop-info", sandbase.Params{
		"shop_id": "gzsaiboro",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | string | yes | The seller's store subdomain, such as gzsaiboro for gzsaiboro.en.alibaba.com (a store at xxx.trustpass.alibaba.com is written xxx.trustpass), as found in shop_id on product and seller rows, or a store link. The numeric…  |

## Details

This endpoint returns profile details for an Alibaba.com seller, including business registration data, verification badges, performance ratings, and full product category hierarchies. It requires a store subdomain, TrustPass identifier, or shop URL. Direct contact details are excluded.

### Use cases

- Verify supplier credentials such as inspection agency reports, gold supplier status, and onsite check records.
- Evaluate supplier reliability using historical repurchase rates, on-time delivery percentages, and average response times.
- Assess manufacturing scale through factory floor area, export history, and employee headcount.
- Extract category group IDs to look up specific product subsets from the seller.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "gzsaiboro"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | The seller's store subdomain, such as gzsaiboro for gzsaiboro.en.alibaba.com (a store at xxx.trustpass.alibaba.com is written xxx.trustpass), as found in shop_id on product and seller rows, or a store link. The numeric company_id is not accepted here. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "alibaba_intl",
  "results": {
    "ability_tags": [
      "Total floorspace (3,000㎡)"
    ],
    "business_type": "Manufacturer, Trading Company",
    "certifications": [
      {
        "description": "Clear hybrid magnet case",
        "image_urls": [
          "https://sc04.alicdn.com/kf/H553c053a81674d088dbb140825b819aat.png"
        ],
        "issued_by": "SGS",
        "name": "SVHC",
        "number": "CANEC25029403502",
        "type": "INSPECTION_REPORT",
        "valid_period_label": "02/15/2026 - 10/29/2027"
      }
    ],
    "collected_at": "2026-12-27T09:02:07+00:00",
    "company_id": "239812020",
    "country_code": "CN",
    "employee_count": 83,
    "export_years": 12,
    "factory_area_m2": 3000,
    "founded_year": 2014,
    "half_year_order_count": 220,
    "half_year_sales_amount_label": "200,000+",
    "identity_label": "Custom Manufacturer",
    "inspection_company": "SGS Group",
    "is_business_type_verified": true,
    "is_gold_supplier": true,
    "is_onsite_checked": true,
    "is_verified": true,
    "join_years": 10,
    "location": "Guangdong, China",
    "logo_url": "https://sc04.alicdn.com/kf/HTB1OmztPFXXXXaMXVXXq6xXFXXXE.jpg",
    "main_customer_types": [
      "Brand business"
    ],
    "main_markets": [
      "North America"
    ],
    "main_markets_detail": [
      {
        "name": "North America",
        "revenue_percent": 35
      }
    ],
    "main_products": [
      "Phone Cases"
    ],
    "on_time_delivery_rate": 100,
    "platform": "alibaba_intl",
    "product_count": 809,
    "product_groups": [
      {
        "children": [
          {
            "children": [],
            "id": "940958726",
            "name": "BD",
            "url": "https://gzsaiboro.en.alibaba.com/productgrouplist-940958726/BD.html"
          }
        ],
        "id": "818623615",
        "name": "TOP SELLING",
        "url": "https://gzsaiboro.en.alibaba.com/productgrouplist-818623615/TOP_SELLING.html"
      }
    ],
    "rank_label": "#20 top-selling supplier in Mobile Phone Cases",
    "rating": 4.8,
    "rating_count": 92,
    "rating_details": [
      {
        "dimension": "supplierServices",
        "rating": 4.7,
        "star_counts": {
          "1": 2,
          "2": 0,
          "3": 3,
          "4": 9,
          "5": 78
        }
      }
    ],
    "rating_label": "Very satisfied",
    "rating_scale": 5,
    "repurchase_rate": 28,
    "response_time_label": "≤4h",
    "seller_id": "3172971229",
    "shop_id": "gzsaiboro",
    "shop_name": "Guangzhou Saiboro Electronic Technology Co., Ltd."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.shop_name` | The official business name of the store. |
| `results.company_id` | The platform's numeric company identifier. |
| `results.is_verified` | Indicates whether the seller has completed platform verification. |
| `results.repurchase_rate` | The percentage of buyers who placed repeated orders with this supplier. |
| `results.on_time_delivery_rate` | The percentage of shipments dispatched within the agreed lead time. |
| `results.product_groups[].id` | The unique identifier for a root product category group. |
| `results.product_groups[].children[].id` | The unique identifier for a subgroup category. |
| `results.certifications[].issued_by` | The testing agency or organization that issued the compliance report. |
| `results.rating_details[].dimension` | The specific evaluation metric, such as product quality or shipping time. |

### Notes

- Accepts a store subdomain (such as gzsaiboro), a TrustPass string (such as xxx.trustpass), or a full shop URL as the shop_id.
- Numeric company identifiers cannot be passed into the shop_id parameter.
- Direct contact details like phone numbers and email addresses are omitted by the platform.
- Category group IDs found in product_groups can be used to filter store inventory on catalog endpoints.

### Pricing

$0.001437 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/shop-info.json`](../../../catalog/models/alibaba-com/shop-info.json) · Store page: https://www.sandbase.ai/model/alibaba-com/shop-info
