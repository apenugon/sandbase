# Pinduoduo Product Reviews API: pricing, parameters and code examples

`pinduoduo/reviews` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Freviews#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List buyer reviews for a specific Pinduoduo product by product ID or product URL, with options to filter by review type or tag.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/reviews", "product_id": "895891365877"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/reviews', {'product_id': '895891365877'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/reviews", {
  "product_id": "895891365877"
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
	result, err := c.Run(ctx, "pinduoduo/reviews", sandbase.Params{
		"product_id": "895891365877",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `filter` | string |  | Which reviews: all (default, mostly five-star reviews with photos), latest (newest reviews, including low ratings and ones without photos; the platform shows only a few dozen), append (with a follow-up), picture (with…  |
| `tag_id` | string |  | Return only the reviews under one tag: the id of an entry in review_tags on product_detail, including tags the platform marks as negative. When it is set, filter has no effect.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 reviews per page; each page counts as one call.  |
| `product_id` | string | yes | The product: its product ID (goods_id, a digit string such as 850985853262, the id on search and other product rows) or a product link carrying goods_id. Other forms are rejected.  |

## Details

Retrieves paginated customer reviews for a single Pinduoduo product, returning 10 reviews per page in platform order. It requires a product ID or product URL and supports filtering by review attributes such as photos, follow-ups, or specific review tags. Each entry contains ratings, review text, author details, purchased SKU specifications, and seller interactions.

### Use cases

- Analyze buyer feedback and satisfaction ratings on specific product variations.
- Inspect review media such as photos and seller replies for quality verification.
- Track low-rating or newly added reviews using the latest filter.
- Filter customer feedback by specific platform tags to assess recurring issues or highlights.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "895891365877"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | The product: its product ID (goods_id, a digit string such as 850985853262, the id on search and other product rows) or a product link carrying goods_id. Other forms are rejected. |
| `filter` | string | No | Which reviews: all (default, mostly five-star reviews with photos), latest (newest reviews, including low ratings and ones without photos; the platform shows only a few dozen), append (with a follow-up), picture (with photos) or sku (the platform's by-option tab). Other values are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 reviews per page; each page counts as one call. |
| `tag_id` | string | No | Return only the reviews under one tag: the id of an entry in review_tags on product_detail, including tags the platform marks as negative. When it is set, filter has no effect. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 10,
  "next_page_token": "pt1.Jq2IkXrwrx1W-c-Dyo_FpK5-DADdVj-C-bgk5SCnWuq-MzdS6VQjMq5IaiRWqmtg8lS8-1g7EubYWvfxrCsyG9O4sGYGDXHO6uz-LIhTsZHcfmrr_pGswuyEaSUSkBsCGqlM61KR9cVkFCOoCClXFOS8a...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinduoduo",
  "results": [
    {
      "author_avatar_url": "https://avatar3.pddpic.com/a/Q0xRZ2NnajdHWmpKNFpuSlp2TUV1Y09oRjVURXNoZVF6QT09djA0-1764816429?imageMogr2/thumbnail/100x",
      "author_name": "爱慕斯两枪头",
      "collected_at": "2026-12-27T08:43:02+00:00",
      "desc_score": 5,
      "followup_text": "此用户未填写文字评论",
      "id": "770115568847314933",
      "image_urls": [
        "https://review.pddpic.com/review-image-secure/2026-08-21/8fde18da-d11f-46dd-b6ea-7f9b7e0e19cc.jpeg"
      ],
      "is_anonymous": false,
      "is_verified_purchase": true,
      "like_count": 68,
      "logistics_score": 5,
      "platform": "pinduoduo",
      "posted_at": "2026-08-21T00:00:00+00:00",
      "product_id": "895891365877",
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "reply_count": 18,
      "seller_reply": "https://file-link.pinduoduo.com/bxc2gSZFn5",
      "service_score": 5,
      "sku_id": "1851050457685",
      "specs": [
        {
          "name": "型号",
          "value": "【配赠礼袋】52度水晶剑  500ml*2瓶"
        }
      ],
      "text": "1. 水晶剑果然名不虚传，窖香纯正，入口绵甜，落喉干净，第二天不上头，口粮宴请首选！\n​\n2. 纯粮浓香，酒体透亮挂杯明显，酒香不刺鼻，口感醇厚，性价比拉满，多次回购",
      "variant_label": "型号:【配赠礼袋】52度水晶剑  500ml*2瓶"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of reviews returned in the current page. |
| `next_page_token` | Token to pass in the next request to fetch the subsequent page of reviews. |
| `pagination.has_more` | Indicates whether more review pages are available. |
| `results[].id` | Unique platform identifier for the review. |
| `results[].rating` | Product star rating given by the reviewer, on a scale from 1 to 5. |
| `results[].text` | Main review text submitted by the buyer. |
| `results[].followup_text` | Additional follow-up feedback text added by the buyer after the initial review. |
| `results[].specs[].value` | Attribute value of the specific product variant purchased by the reviewer. |
| `results[].desc_score` | Shop rating score for item description accuracy. |
| `results[].seller_reply` | Response text or link provided by the seller to the review. |

### Notes

- The product_id parameter accepts a numerical goods_id string or a valid product link containing the goods_id.
- Pagination delivers 10 reviews per page; pass next_page_token into page_token with unchanged parameters to retrieve the next set.
- Setting tag_id overrides any filter selection and limits results strictly to reviews under that specific tag ID.
- Products without reviews return an empty results list, and total review counts can be found on the product detail endpoint.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/reviews.json`](../../../catalog/models/pinduoduo/reviews.json) · Store page: https://www.sandbase.ai/model/pinduoduo/reviews
