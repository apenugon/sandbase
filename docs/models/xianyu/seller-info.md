# Xianyu Seller Profile Details API: pricing, parameters and code examples

`xianyu/seller-info` · data API · Xianyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xianyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xianyu%2Fseller-info#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

Get public profile details, reputation scores, and listing metrics for a specific Xianyu seller using their seller ID or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fseller-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fseller-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/seller-info", "seller_id": "3575855987"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xianyu/seller-info', {'seller_id': '3575855987'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xianyu/seller-info", {
  "seller_id": "3575855987"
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
	result, err := c.Run(ctx, "xianyu/seller-info", sandbase.Params{
		"seller_id": "3575855987",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xianyu/seller-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seller_id` | string | yes | The Xianyu seller: a numeric seller ID (the seller_id returned by item_detail and seller_items) or a seller profile link https://www.goofish.com/personal?userId=<digits>. Other forms return 422; a seller that does not…  |

## Details

Retrieve public seller information from Xianyu, including account metadata, follower counts, and location. It returns credit ratings and shop evaluation metrics when available for the account. Input requires a numeric seller ID or a personal profile link.

### Use cases

- Verify seller credibility and Zhima credit status before initiating transactions.
- Monitor inventory volume and catalog size across competitor merchants.
- Assess store quality ratings and positive feedback percentages for commercial vendors.
- Extract profile information such as nicknames and avatars for user directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xianyu/seller-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "3575855987"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | The Xianyu seller: a numeric seller ID (the seller_id returned by item_detail and seller_items) or a seller profile link https://www.goofish.com/personal?userId=<digits>. Other forms return 422; a seller that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_info",
  "platform": "xianyu",
  "results": {
    "collected_at": "2026-12-27T15:00:38+00:00",
    "follower_count": 66,
    "following_count": 21,
    "ip_location": "河南省",
    "platform": "xianyu",
    "review_count": 173,
    "seller_avatar_url": "https://gtms03.alicdn.com/tps/i3/TB1LFGeKVXXXXbCaXXX07tlTXXX-200-200.png",
    "seller_bio": "无拘无束！",
    "seller_credit_level": 5,
    "seller_id": "3575855987",
    "seller_name": "云自闲86",
    "seller_url": "https://www.goofish.com/personal?userId=3575855987",
    "seller_zhima_level": "卖家信用极好",
    "shop_level": "L3",
    "shop_positive_rate": 100,
    "shop_review_count": 122,
    "total_product_count": 279
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.seller_id` | The unique numeric identifier of the seller account. |
| `results.seller_name` | The public display name of the seller. |
| `results.ip_location` | The geographical province or region displayed on the profile. |
| `results.total_product_count` | The total number of listings displayed on the profile, including both available and sold items. |
| `results.seller_zhima_level` | The Zhima credit rating label assigned to the seller. |
| `results.seller_credit_level` | The numeric credit tier of the seller account. |
| `results.shop_level` | The level tier assigned to accounts operating a Xianyu shop. |
| `results.shop_positive_rate` | The percentage of positive customer feedback received by the shop. |

### Notes

- Accepts either a numeric seller ID or a full personal profile link containing the user ID.
- Unsupported input formats result in a 422 response.
- A seller ID that does not exist yields an empty result object.
- Shop fields including shop_level, shop_positive_rate, and shop_review_count only appear for accounts operating a shop.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xianyu/seller-info.json`](../../../catalog/models/xianyu/seller-info.json) · Store page: https://www.sandbase.ai/model/xianyu/seller-info
