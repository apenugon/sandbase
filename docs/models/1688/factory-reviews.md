# 1688 Shop Product Reviews API: pricing, parameters and code examples

`1688/factory-reviews` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Ffactory-reviews#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List customer reviews across all products of a 1688 factory or shop by seller member ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ffactory-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ffactory-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/factory-reviews", "member_id": "b2b-2049233943"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/factory-reviews', {'member_id': 'b2b-2049233943'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/factory-reviews", {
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
	result, err := c.Run(ctx, "1688/factory-reviews", sandbase.Params{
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

Same call via the path form: `POST /v1/api/1688/factory-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `member_id` | string | yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 reviews per page; each page counts as one call.  |

## Details

This endpoint returns customer feedback and ratings across all items offered by a specific 1688 seller or factory. It accepts a seller member ID and provides review text, images, ratings, order details, buyer profile indicators, and associated product metadata. Subsequent pages can be retrieved using pagination tokens.

### Use cases

- Audit customer satisfaction and recurring quality complaints across a prospective manufacturer's catalog.
- Track buyer sentiment and feedback trends for specific suppliers over time.
- Identify repeat customer ratios and buyer tier distribution for factory reliability checks.
- Collect real product photos uploaded by customers to evaluate production finishes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/factory-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"member_id": "b2b-2049233943"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `member_id` | string | Yes | The seller's member ID, mostly starting with b2b- (such as b2b-2049233943): the member_id on factory and shop rows or seller_member_id on product rows; a shop link carrying memberId= also works. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 reviews per page; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "factory_reviews",
  "count": 10,
  "next_page_token": "pt1.DziWiW0HUxstg-aWOO_m8olts6posVvXJcbQCJnuxUxT61M-gk5l4MoXKdtOwLlqVIsUAErqTaM85zxuR6-UROuCW_Ha0tMp9NgbcH4xi3SZYhqas_3XqtrA6ZSAojxulvemUNZ4h6_s0g1KPGsrsgfTb...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "buyer_level": "L3",
      "buyer_nick": "t**6",
      "collected_at": "2026-12-27T14:45:28+00:00",
      "content": "I bought this several times. \nYou can follow me on TikTok PROSIVA GLOBAL IMPORTS 🇬🇭 for free links of suppliers",
      "is_anonymous": false,
      "is_repeat_buyer": false,
      "is_system_review": false,
      "platform": "1688",
      "product_id": "807719171106",
      "product_price": 11.54,
      "product_title": "不锈钢真空美式小口瓶户外保温杯大容量运动水杯保冷水杯跨境定制",
      "product_url": "https://detail.1688.com/offer/807719171106.html",
      "published_at": "2026-12-23T00:09:49+00:00",
      "quantity": 4,
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "review_id": "41633138184",
      "seller_nick": "金**易",
      "sku_text": "颜色：小口瓶 紫蓝色橡胶漆；容量：500ml | 颜色：小口瓶 橙色橡胶漆；容量：500ml | 颜色：小口瓶 灰色橡胶漆；容量：500ml",
      "unit": "个"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].review_id` | Unique identifier for the customer review. |
| `results[].content` | Text feedback submitted by the buyer. |
| `results[].rating` | Numeric score given by the buyer out of the rating scale. |
| `results[].images[]` | URL of an image uploaded with the customer review. |
| `results[].product_id` | Identifier of the item evaluated in the review. |
| `results[].product_title` | Title of the evaluated product. |
| `results[].sku_text` | Selected specifications and variant options of the item. |
| `results[].buyer_nick` | Masked username of the customer who left the review. |
| `results[].is_repeat_buyer` | Indicates whether the reviewer has ordered from the seller before. |
| `next_page_token` | Token to pass into page_token on the next request to retrieve the following page. |

### Notes

- The member_id parameter accepts a seller's member ID (typically starting with b2b-) or a shop link containing memberId=.
- Each call returns up to 10 reviews per page.
- To access subsequent pages, pass the next_page_token value into the page_token parameter with all other parameters unchanged.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/factory-reviews.json`](../../../catalog/models/1688/factory-reviews.json) · Store page: https://www.sandbase.ai/model/1688/factory-reviews
