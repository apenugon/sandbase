# Pinduoduo Shop Details API: pricing, parameters and code examples

`pinduoduo/shop-info` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fshop-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Retrieve profile information, follower counts, sales volume labels, and category catalogs for a Pinduoduo shop using its shop ID or store link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/shop-info", "shop_id": "815566846"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/shop-info', {'shop_id': '815566846'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/shop-info", {
  "shop_id": "815566846"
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
	result, err := c.Run(ctx, "pinduoduo/shop-info", sandbase.Params{
		"shop_id": "815566846",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | string | yes | The shop to read: its shop ID (mall_id, a digit string such as 815566846, the shop_id on live_ranking rows) or a shop link carrying mall_id. Other forms are rejected.  |

## Details

This API returns profile data for a single Pinduoduo storefront, including operating status, follower numbers, service commitments, and internal category listings. It requires a numerical shop ID (mall_id) or a shop URL containing the mall identifier. If the target shop does not exist or has closed, the response yields empty results.

### Use cases

- Assess competitor catalog sizes and service guarantees across specific retail categories.
- Track follower growth and estimated sales milestones for target merchant storefronts.
- Verify whether a merchant storefront remains active and currently carries inventory.
- Extract category structures and product distribution across an individual shop.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "815566846"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | The shop to read: its shop ID (mall_id, a digit string such as 815566846, the shop_id on live_ranking rows) or a shop link carrying mall_id. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "pinduoduo",
  "results": {
    "categories": [
      {
        "id": "20493",
        "level": 1,
        "name": "内衣",
        "product_count": 21
      }
    ],
    "collected_at": "2026-12-27T08:42:59+00:00",
    "description": "小店主营各种时尚女装",
    "follower_count": 1640000,
    "follower_count_estimated": true,
    "follower_count_label": "164万",
    "has_goods": true,
    "is_open": true,
    "logo_url": "https://promotion.pddpic.com/push-ai-generate-logo-tx/20251029/20251029194923_a605a31207d94a76.png",
    "open_years_label": "7年老店",
    "platform": "pinduoduo",
    "product_count": 22,
    "sales_count_label": "本店已拼: 62.7万+件",
    "service_tags": [
      "退货包运费"
    ],
    "shop_id": "815566846",
    "shop_name": "宁昕服饰",
    "tags": [
      "保暖裤热门关注榜第2名"
    ],
    "url": "https://mobile.yangkeduo.com/mall_page.html?mall_id=815566846"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.shop_id` | The unique numerical identifier for the shop. |
| `results.shop_name` | The public display name of the shop. |
| `results.is_open` | Indicates whether the merchant storefront is actively open. |
| `results.follower_count` | The total count of shop followers, converted to an integer when displayed in abbreviated Chinese units. |
| `results.follower_count_estimated` | Indicates whether the follower count is estimated from an abbreviated platform display label. |
| `results.sales_count_label` | The formatted text string representing items sold by the store as displayed on the platform. |
| `results.service_tags[]` | Service guarantees and return policies provided by the merchant. |
| `results.categories[].name` | The name of an internal product category defined by the shop. |
| `results.categories[].product_count` | The number of active products listed under the specific shop category. |

### Notes

- The shop_id parameter accepts either a numerical mall_id string or a store URL containing the mall_id parameter.
- Shops that do not exist or have closed return an empty results object.
- Large follower numbers presented in abbreviated platform notation are converted to integers, setting follower_count_estimated to true.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/shop-info.json`](../../../catalog/models/pinduoduo/shop-info.json) · Store page: https://www.sandbase.ai/model/pinduoduo/shop-info
