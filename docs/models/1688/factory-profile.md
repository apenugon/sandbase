# 1688 Factory Profile API: pricing, parameters and code examples

`1688/factory-profile` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Ffactory-profile#inspect)

**Price:** $0.001917 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive factory information for a 1688 seller using their member ID. Returns business registration, facilities, production capacity, ratings, rankings, and media assets.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001917 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001917)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ffactory-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ffactory-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/factory-profile", "member_id": "b2b-2241090583"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/factory-profile', {'member_id': 'b2b-2241090583'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/factory-profile", {
  "member_id": "b2b-2241090583"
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
	result, err := c.Run(ctx, "1688/factory-profile", sandbase.Params{
		"member_id": "b2b-2241090583",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/factory-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `member_id` | string | yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected.  |

## Details

This endpoint returns detailed profile and verification records for a specific factory on 1688. It requires the seller's member ID, commonly found on product listings and shop links. The output provides registration details, equipment inventories, production metrics, and performance scores.

### Use cases

- Verify factory manufacturing credentials and official business registrations before placing bulk orders.
- Evaluate operational capacity using machine equipment counts, production line numbers, and floor area.
- Assess supplier reliability through response rates, repurchase rates, and fulfillment percentages.
- Audit supplier qualifications against third-party inspection certifications and platform honor ranks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/factory-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"member_id": "b2b-2241090583"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `member_id` | string | Yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "factory_profile",
  "platform": "alibaba1688",
  "results": {
    "address": "广东省广州市增城区新塘镇兴业南路10号之一四楼",
    "annual_report_count": 12,
    "annual_trade_volume_label": "1000万~2000万",
    "business_change_count": 1,
    "business_registration": {
      "audit_provider": "芝麻企业信用",
      "audited_at": "2026-10-07",
      "business_scope": "机织服装制造;针织或钩针编织服装制造;服饰制造;服装批发;服装零售;",
      "company_name": "广州加俊服装有限公司",
      "credit_code": "91440183304423969T",
      "established_at": "2014-07-04",
      "legal_representative": "邝才淦",
      "registered_address": "广州市增城区新塘镇兴业南路26号二楼",
      "registered_capital_label": "100万元",
      "registration_authority": "广州市增城区市场监督管理局"
    },
    "category_ids": [
      "10166"
    ],
    "certifications": [
      "营业执照"
    ],
    "collected_at": "2026-12-27T14:45:23+00:00",
    "description": "加俊时尚牛仔服装有限公司，总部位于中国牛仔之乡广州新塘，是一家多元化的现代化服装企业。我们专注于时尚牛仔裤和其他全品类服装，运用多种工艺，包括牛仔印花、多袋工装、高棉牛仔、绣花、贴布等时尚加工技术。同时，我们提供包工包料、来图产品定制以及辅料加工等全面服务。多年来，我们一直秉承 '质量第一，信誉至上' 的经营理念...",
    "dishonest_record_count": 0,
    "employee_count": 32,
    "employee_count_label": "11~50人",
    "equipment": [
      {
        "brand": "JUKI",
        "count": 46,
        "model": "常规平车",
        "name": "常规平车缝纫机"
      }
    ],
    "established_at": "2014-07-04",
    "factory_area_m2": 1800,
    "factory_badge_label": "金牌制造",
    "factory_badge_level_label": "1钻",
    "factory_rankings": [
      {
        "category_id": "201560705",
        "name": "女士牛仔外套服务榜",
        "rank": 2,
        "rank_type": "service"
      }
    ],
    "fulfillment_rate": 100,
    "has_vat_invoice": true,
    "honor_tags": [
      "2026上榜一钻工厂"
    ],
    "image_urls": [
      "https://cbu01.alicdn.com/i1/2241090583/O1CN01c9C1bv1GB41Vg4ZxQ_!!2241090583-2-cbucrm.png"
    ],
    "intellectual_property_count": 0,
    "interested_buyer_count": 69,
    "is_factory": true,
    "is_source_flagship": false,
    "is_strength_merchant": true,
    "is_super_factory": true,
    "latitude": 23.130553,
    "location": "广州",
    "longitude": 113.619155,
    "main_product_names": [
      "女式牛仔裤"
    ],
    "member_id": "b2b-2241090583",
    "min_order_quantity": 50,
    "min_order_quantity_label": "50件",
    "monthly_output_label": "101~200万",
    "own_brands": [
      "爱的牵挂"
    ],
    "partner_customers": [
      "合肥纳古贸易有限责任公司"
    ],
    "patent_count": 0,
    "platform": "1688"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.member_id` | The unique identifier of the factory seller, typically prefixed with b2b-. |
| `results.business_registration.company_name` | The legally registered corporate name of the factory operating the store. |
| `results.business_registration.credit_code` | The unified social credit code listed on the factory's official business license. |
| `results.factory_area_m2` | The total manufacturing floor space of the facility measured in square meters. |
| `results.equipment[].name` | The name or type of manufacturing machinery registered to the factory. |
| `results.factory_rankings[].rank` | The position of the factory within specific category benchmark lists. |
| `results.fulfillment_rate` | The percentage score representing completed order delivery commitments from 0 to 100. |
| `results.repurchase_rate` | The percentage score of returning buyers purchasing from the factory. |
| `results.processing_modes[]` | The production and manufacturing models offered by the supplier, such as custom sample processing. |
| `results.image_urls[]` | Direct links to photos showcasing the factory's facilities, workshops, and premises. |

### Notes

- The member_id parameter requires the seller's identifier usually prefixed with 'b2b-', or a direct 1688 shop URL containing 'memberId='.
- Performance metrics including fulfillment_rate, repurchase_rate, and response_rate are integers from 0 to 100.
- This endpoint retrieves single factory profiles and does not support pagination.

### Pricing

$0.001917 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/factory-profile.json`](../../../catalog/models/1688/factory-profile.json) · Store page: https://www.sandbase.ai/model/1688/factory-profile
