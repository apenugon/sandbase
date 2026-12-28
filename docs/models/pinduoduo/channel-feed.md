# Pinduoduo Channel Section Products API: pricing, parameters and code examples

`pinduoduo/channel-feed` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fchannel-feed#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List product listings from a specific Pinduoduo channel section using its channel identifier. Returns paginated product details including pricing tiers, category tags, images, and sales count text.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fchannel-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fchannel-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/channel-feed", "channel": "TFRQ0v00000Y_137709"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/channel-feed', {'channel': 'TFRQ0v00000Y_137709'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/channel-feed", {
  "channel": "TFRQ0v00000Y_137709"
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
	result, err := c.Run(ctx, "pinduoduo/channel-feed", sandbase.Params{
		"channel": "TFRQ0v00000Y_137709",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/channel-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `channel` | string | yes | A channel section: the id on a channels row, such as TFRQ0v00000Y_137709 (food in the Ten Billion Subsidy). Other forms are rejected.  |
| `page_token` | string |  | Page token for home_feed and channel_feed. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds about 20…  |

## Details

This endpoint returns paginated product feeds for a selected Pinduoduo channel section, such as food categories within promotional programs. It requires a valid channel identifier string and accepts an optional page token for navigating subsequent batches of results. Each response yields approximately 20 ranked product items alongside prices in CNY, sales tags, and media links.

### Use cases

- Monitor product recommendations and ranking positions within specific promotional channels.
- Track price changes and multi-tier pricing structures across subsidized channel sections.
- Extract product imagery and category metadata for catalog benchmarking.
- Evaluate channel-level brand presence and promotional sales badges over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/channel-feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel": "TFRQ0v00000Y_137709"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `channel` | string | Yes | A channel section: the id on a channels row, such as TFRQ0v00000Y_137709 (food in the Ten Billion Subsidy). Other forms are rejected. |
| `page_token` | string | No | Page token for home_feed and channel_feed. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds about 20 products and counts as one call; home_feed runs to 80 to 90 products in all, and channel_feed accepts only the last 3 page tokens. The last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel_feed",
  "count": 20,
  "next_page_token": "pt1.25AMehyoG-mlmQWfnxEbElKS7hqZ6382V8-E-lz0HyztYOItfTz_xuWZsHsD1u2WXCGhfU4L4csojdq2mSicxwRLHzcbHsFDqpZpyGyOku4LOFV9D27dQIfcX5T5h67OXz2ALt4EIBxs7Dzk8AqzyYtER...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinduoduo",
  "results": [
    {
      "brand_id": "104663",
      "category_ids": [
        "6758"
      ],
      "collected_at": "2026-12-27T08:42:55+00:00",
      "currency": "CNY",
      "group_price": 699,
      "id": "242320024935",
      "image_urls": [
        "https://img.pddpic.com/mms-goods-image/2026-12-17/c6ff5952-330f-4e14-90d3-b72fe4292404.jpeg"
      ],
      "original_price": 701,
      "platform": "pinduoduo",
      "price": 248,
      "rank": 1,
      "sales_count_label": "本店已拼10.3万+件",
      "single_buy_price": 700,
      "tags": [
        "分期付款"
      ],
      "title": "贵州鸭溪窖酒醇酿 52度500ml*6瓶浓香型白酒整箱纯粮食酒浓头酱尾",
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=242320024935"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique product identifier. |
| `results[].title` | The title of the product listing. |
| `results[].price` | The current selling price in CNY, reflecting the cheapest option available for multi-option products. |
| `results[].group_price` | The group-buy price in CNY before promotional discounts. |
| `results[].sales_count_label` | The promotional sales count text as displayed on the platform, typically aggregated for the shop. |
| `results[].rank` | The sequential rank position of the item within the channel feed across pages. |
| `results[].category_ids` | A list of category identifiers assigned to the product. |
| `results[].image_urls` | An array of direct URLs to the product images. |
| `next_page_token` | A token passed back into subsequent requests to retrieve the next page of results. |

### Notes

- The channel parameter requires an exact section identifier format, such as TFRQ0v00000Y_137709.
- To retrieve subsequent pages, supply next_page_token into page_token without changing other parameters.
- Only the last 3 page tokens remain valid; older tokens result in an error.
- The last page of results omits the next_page_token field.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/channel-feed.json`](../../../catalog/models/pinduoduo/channel-feed.json) · Store page: https://www.sandbase.ai/model/pinduoduo/channel-feed
