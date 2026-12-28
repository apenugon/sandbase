# Xianyu Channel Section Products API: pricing, parameters and code examples

`xianyu/channel-feed` · data API · Xianyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xianyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xianyu%2Fchannel-feed#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List items featured in specific Xianyu home-page category channels such as digital goods, fashion, or anime collectibles.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fchannel-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fchannel-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/channel-feed", "channel": "digital"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xianyu/channel-feed', {'channel': 'digital'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xianyu/channel-feed", {
  "channel": "digital"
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
	result, err := c.Run(ctx, "xianyu/channel-feed", sandbase.Params{
		"channel": "digital",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xianyu/channel-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `channel` | string | yes | Which home-page channel: fashion (wardrobe bargains), anime (anime and collectibles), digital (phones and electronics), coupons (cards and vouchers) or bargains (bargain picks).  |

## Details

Retrieve product listings displayed on Xianyu home-page channel feeds including fashion, anime, digital, coupons, and bargains. Requests accept a specific channel identifier and an optional limit to cap the result count. The output contains listing details, seller identifiers, pricing, and feed rankings.

### Use cases

- Track trending second-hand electronics highlighted on the platform feed.
- Monitor asking prices and condition tags across specific niche channels.
- Measure buyer demand patterns using item want counts on top-ranked channel goods.
- Identify prominent sellers appearing in bargain and coupon sections.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xianyu/channel-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel": "digital"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `channel` | string | Yes | Which home-page channel: fashion (wardrobe bargains), anime (anime and collectibles), digital (phones and electronics), coupons (cards and vouchers) or bargains (bargain picks). |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel_feed",
  "count": 26,
  "platform": "xianyu",
  "results": [
    {
      "category_id": "50025387",
      "channel_name": "手机数码",
      "city": "包头",
      "collected_at": "2026-12-27T15:00:42+00:00",
      "currency": "CNY",
      "has_video": false,
      "image_url": "https://img.alicdn.com/bao/uploaded/i3/O1CN01PQzVnm1j0BIxzcHEg_!!53-fleamarket.heic",
      "images": [
        "https://img.alicdn.com/bao/uploaded/i3/O1CN01PQzVnm1j0BIxzcHEg_!!53-fleamarket.heic"
      ],
      "is_auction": false,
      "item_id": "787352306867",
      "platform": "xianyu",
      "price": 120,
      "rank": 1,
      "seller_avatar_url": "https://gtms03.alicdn.com/tps/i3/TB1LFGeKVXXXXbCaXXX07tlTXXX-200-200.png",
      "seller_name": "碧***岚",
      "tags": [
        "Apple/苹果"
      ],
      "title": "ipad2，16G，没怎么用，机器包装盒都在，系统版本低，一 些主流都应用安装不了，机器成色好，有喜欢收藏或有特别用处的",
      "url": "https://www.goofish.com/item?id=787352306867",
      "want_count": 142
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].item_id` | Unique numeric identifier for the product listing. |
| `results[].rank` | Display position of the item within the channel feed starting from 1. |
| `results[].title` | Text description and title provided by the seller. |
| `results[].price` | Current listing price of the item in the local currency. |
| `results[].channel_name` | Localized Chinese name of the selected home-page channel. |
| `results[].city` | City location associated with the listing seller. |
| `results[].want_count` | Total count of users who marked interest in the product. |
| `results[].tags[]` | Attribute labels assigned to the listing, such as brand, condition, or seller tier. |

### Notes

- Accepted channel parameter values are fashion, anime, digital, coupons, and bargains.
- Only the initial page of the channel feed is available, and pagination is not supported.
- Setting the limit parameter restricts the total entries returned up to the maximum available on the page.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xianyu/channel-feed.json`](../../../catalog/models/xianyu/channel-feed.json) · Store page: https://www.sandbase.ai/model/xianyu/channel-feed
