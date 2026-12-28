# Weidian Shop Profile Details API: pricing, parameters and code examples

`weidian/shop-info` · data API · Weidian · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weidian.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weidian%2Fshop-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get public profile details for a Weidian shop using its numeric shop ID or store URL, including store metadata, notices, and buyer tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weidian%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weidian%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weidian/shop-info", "shop_id": "1291401858"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weidian/shop-info', {'shop_id': '1291401858'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weidian/shop-info", {
  "shop_id": "1291401858"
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
	result, err := c.Run(ctx, "weidian/shop-info", sandbase.Params{
		"shop_id": "1291401858",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weidian/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | string | yes | Shop number, such as 1291401858, or the shop's weidian.com link.  |

## Details

This endpoint returns public profile data for a specific Weidian merchant store. It provides store names, avatar images, banner URLs, shop notices, geographic locations, registration dates, and buyer-submitted tags. Requests require a Weidian shop ID or direct store link.

### Use cases

- Verify merchant identity and registration history before partnering with a vendor.
- Aggregate customer reputation tags and sentiment summaries for e-commerce sellers.
- Extract merchant notices and policy text for platform compliance monitoring.
- Track store branding assets such as logos and banner covers over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weidian/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "1291401858"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | string | Yes | Shop number, such as 1291401858, or the shop's weidian.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "weidian",
  "results": {
    "avatar_url": "https://si.geilicdn.com/bj-wd-1291401858-1534833874550-1154808673_250_250.jpg?w=250&h=250",
    "collected_at": "2026-12-27T16:47:08+08:00",
    "cover_url": "https://si.geilicdn.com/bj-wd-1291401858-1536130326959-990620630_640_320.jpg?w=640&h=330&cp=1",
    "created_at": "2018-05-07T17:53:54+08:00",
    "credit_level": "微店等级评分",
    "location": "中国-浙江-杭州",
    "name": "DEER鹿 外贸家居",
    "notice": "小店为方便代理下单店铺。和专柜不同随意退，非质量问题不作退换。质量问题请在第一时间联系客服（纯原尾单，微小瑕疵不作为质量问题）！",
    "platform": "weidian",
    "seller_id": "1291401858",
    "shop_id": "1291401858",
    "tags": [
      {
        "count": 127,
        "tag": "值得信赖"
      }
    ],
    "url": "https://weidian.com/?userid=1291401858"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The public display name of the shop. |
| `results.shop_id` | The unique numeric identifier of the shop. |
| `results.created_at` | The timestamp indicating when the shop opened. |
| `results.location` | The geographic region or city where the merchant is registered. |
| `results.notice` | The public announcement or return policy text provided by the shop owner. |
| `results.avatar_url` | The direct URL to the shop logo or avatar image. |
| `results.cover_url` | The direct URL to the shop banner or cover image. |
| `results.tags[].tag` | The text label of a buyer review tag assigned to the store. |
| `results.tags[].count` | The total number of buyers who selected the associated tag. |

### Notes

- Accepts either a numeric shop ID or a complete weidian.com store link as the shop_id parameter.
- Timestamps use ISO 8601 formatting and include timezone offsets.
- Buyer tags list aggregated positive reputation feedback alongside their count totals.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weidian/shop-info.json`](../../../catalog/models/weidian/shop-info.json) · Store page: https://www.sandbase.ai/model/weidian/shop-info
