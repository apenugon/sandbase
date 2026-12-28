# 1688 Similar Factories API: pricing, parameters and code examples

`1688/similar-factories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fsimilar-factories#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List alternative 1688 manufacturing suppliers matching a target factory's product domain and capabilities. Requires the seller member ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fsimilar-factories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fsimilar-factories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/similar-factories", "member_id": "b2b-2049233943"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/similar-factories', {'member_id': 'b2b-2049233943'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/similar-factories", {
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
	result, err := c.Run(ctx, "1688/similar-factories", sandbase.Params{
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

Same call via the path form: `POST /v1/api/1688/similar-factories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `member_id` | string | yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 15 factories per page, without factories given on…  |

## Details

This endpoint returns up to 15 alternative factories matching a specified seller's profile, including production scale, staff size, trust metrics, operational performance rates, and sample inventory items. Queries require a valid seller member ID from 1688. Pagination uses cursor tokens returned in each response to step through additional factory matches.

### Use cases

- Identify backup manufacturing vendors with comparable production capacity to mitigate supply chain disruptions.
- Benchmark factory performance metrics such as repurchase rate and response speed against competitors in the same vertical.
- Locate certified manufacturing partners holding specific compliance credentials like ISO 9001 and third-party audit reports.
- Audit supplier concentration by discovering competing factories within specific industrial clusters and regions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/similar-factories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"member_id": "b2b-2049233943"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `member_id` | string | Yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 15 factories per page, without factories given on earlier pages; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "similar_factories",
  "count": 15,
  "next_page_token": "pt1._AIVACW8GC4iRBGqgmagfrCr_-AaPhWkTo2CaXC94iSR5D0Lmym0bMExqLZZzSpbci9RHbaQiVDOItcXBz0qRwpKwU0L7jU6WMiPONIBRWOA9oxlkEIUSHmvfgr1nIBNe1Z8VoqFW-GmHId0JtJQAxOlw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "category_ids": [
        "201547801"
      ],
      "collected_at": "2026-12-27T14:45:35+00:00",
      "employee_count": 80,
      "factory_area_m2": 10000,
      "factory_badge_label": "无牌工厂",
      "honor_tags": [
        "名创优品代工"
      ],
      "hot_product_count": 31,
      "is_strength_merchant": true,
      "is_super_factory": false,
      "location": "清远",
      "main_product_names": [
        "塑料杯"
      ],
      "member_id": "b2b-277780568534ca6",
      "platform": "1688",
      "products": [
        {
          "bookmark_30d_count": 1,
          "buyer_30d_count": 3,
          "cart_add_30d_count": 0,
          "currency": "CNY",
          "id": "548460532211",
          "image_url": "https://cbu01.alicdn.com/img/ibank/14108199310_1956580223.jpg",
          "min_order_quantity": 1,
          "price": 16.2,
          "selling_point": "宝藏好物",
          "title": "Girlwill冰杯塑料水杯夏季吸管随手杯女创意礼品批发塑料杯子",
          "url": "https://detail.1688.com/offer/548460532211.html"
        }
      ],
      "rank": 1,
      "repurchase_rate": 50,
      "response_rate": 87,
      "review_excerpt": "支持oem和odm",
      "seller_login_id": "伟诚girlwill",
      "shop_name": "清远市伟诚塑料制品有限公司",
      "tags": [
        "ISO 9001认证"
      ],
      "third_party_audits": [
        "sgs"
      ],
      "trust_pass_years": 11,
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-277780568534ca6"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].member_id` | The seller member identifier for the matched factory, commonly prefixed with b2b-. |
| `results[].shop_name` | The legal business name of the factory shop on the platform. |
| `results[].factory_area_m2` | The operating floor area of the manufacturing facility measured in square meters. |
| `results[].employee_count` | The total number of workers employed at the factory. |
| `results[].repurchase_rate` | The seller's repeat buyer frequency represented as a percentage from 0 to 100. |
| `results[].trust_pass_years` | The number of consecutive years the factory has maintained TrustPass verification on 1688. |
| `results[].products[].id` | The item identifier for an offer displayed from this factory's product catalog. |
| `results[].products[].min_order_quantity` | The baseline minimum unit quantity required to order the product. |
| `next_page_token` | The pagination cursor token to provide as page_token in the subsequent call to retrieve the next set of factories. |

### Notes

- The member_id parameter requires the full identifier usually beginning with 'b2b-' or extracted directly from a store URL containing 'memberId='.
- Each call returns up to 15 factories; set page_token to the exact value of next_page_token while keeping member_id unchanged to advance through pages.
- Performance metrics including response_rate, repurchase_rate, and fulfillment_rate are reported as percentages between 0 and 100.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/similar-factories.json`](../../../catalog/models/1688/similar-factories.json) · Store page: https://www.sandbase.ai/model/1688/similar-factories
