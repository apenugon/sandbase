# 1688 Factory Rankings API: pricing, parameters and code examples

`1688/ranked-factories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Franked-factories#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked factories on 1688 for a designated leaf category across service, strength, popularity, or rising performance metrics. Each entry provides supplier credentials, operational metrics, and featured products.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Franked-factories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Franked-factories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/ranked-factories", "category_id": "1043766"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/ranked-factories', {'category_id': '1043766'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/ranked-factories", {
  "category_id": "1043766"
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
	result, err := c.Run(ctx, "1688/ranked-factories", sandbase.Params{
		"category_id": "1043766",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/ranked-factories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rank_type` | string |  | Ranking: service (used when left out), strength, popularity or rising.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 factories per page; each page counts as one call.  |
| `category_id` | string | yes | A leaf category ID: the category_id from ranked_factories_categories or the last of category_ids on other rows, such as 1043766; a category without that ranking returns an empty result.  |

## Details

This endpoint delivers factory leaderboard rankings for a specific 1688 leaf category. It accepts a leaf category identifier and an optional ranking classification to sort suppliers by service, strength, popularity, or rising status. The response includes supplier operational metrics, verified badges, staffing figures, and sample product offerings.

### Use cases

- Benchmark leading manufacturers within a specific merchandise category.
- Screen prospective suppliers using facility area, employee counts, and third-party audit records.
- Evaluate supplier reliability based on fulfillment, response, and repurchase percentages.
- Identify emerging vendors by monitoring the rising factory rankings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/ranked-factories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "1043766"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A leaf category ID: the category_id from ranked_factories_categories or the last of category_ids on other rows, such as 1043766; a category without that ranking returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 factories per page; each page counts as one call. |
| `rank_type` | string | No | Ranking: service (used when left out), strength, popularity or rising. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ranked_factories",
  "count": 20,
  "next_page_token": "pt1.XBCbFhiKSAlyDM3VxSKsM_-lrtdRdqhb6YEPhQTelO4d8O80k-EtPuzFueGnu-MTZEb4nubln9oQ9Bby9nwET5hIFwvGSZ3vFU2vjDaPrSAzrHaflJITBfhbJ6vPCwkGoOKjpUvCoIhcsXhLATkvbdGl9...",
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
      "employee_count": 61,
      "factory_area_m2": 2700,
      "factory_badge_label": "金牌制造",
      "factory_badge_level_label": "4钻",
      "factory_rankings": [
        {
          "name": "保温杯服务榜",
          "rank": 1
        }
      ],
      "fulfillment_rate": 100,
      "honor_tags": [
        "入选金牌制造榜"
      ],
      "is_strength_merchant": true,
      "is_super_factory": true,
      "location": "金华",
      "main_product_names": [
        "保温杯"
      ],
      "member_id": "b2b-2049233943",
      "monthly_custom_buyer_count": 1425,
      "monthly_custom_order_count": 2536,
      "platform": "1688",
      "products": [
        {
          "id": "594208233163",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01wUTcwP1ezwarXumdA_!!2049233943-0-cib.jpg",
          "url": "https://detail.1688.com/offer/594208233163.html"
        }
      ],
      "rank": 1,
      "repurchase_rate": 58,
      "response_rate": 95,
      "seller_login_id": "金华天诺贸易",
      "shop_name": "浙江天诺工贸有限公司",
      "tags": [
        "GOTS / GRS / RCS认证"
      ],
      "third_party_audits": [
        "sgs"
      ],
      "trust_pass_years": 13,
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-2049233943"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | The numeric position of the factory on the specified category ranking list. |
| `results[].shop_name` | The registered business name of the factory shop. |
| `results[].factory_area_m2` | The total operational area of the factory measured in square meters. |
| `results[].employee_count` | The total number of staff employed by the factory. |
| `results[].response_rate` | The percentage of customer inquiries answered by the vendor, scaled from 0 to 100. |
| `results[].fulfillment_rate` | The percentage of orders fulfilled successfully by the factory, scaled from 0 to 100. |
| `results[].repurchase_rate` | The percentage of customers who place repeat orders, scaled from 0 to 100. |
| `results[].third_party_audits[]` | Names of independent inspection agencies that verified the facility, such as SGS or TUV. |
| `results[].products[].url` | Direct link to a featured product listing offered by the factory. |
| `next_page_token` | Pagination token to pass into subsequent requests to retrieve the next 20 factories. |

### Notes

- Requires a valid leaf category ID; categories without an active ranking return an empty results list.
- Defaults to the service leaderboard if rank_type is omitted, with strength, popularity, and rising available as alternatives.
- Results return 20 factories per page; retrieve subsequent records by passing next_page_token into page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/ranked-factories.json`](../../../catalog/models/1688/ranked-factories.json) · Store page: https://www.sandbase.ai/model/1688/ranked-factories
