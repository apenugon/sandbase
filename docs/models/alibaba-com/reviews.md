# Alibaba.com Product Reviews API: pricing, parameters and code examples

`alibaba-com/reviews` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Freviews#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List buyer reviews, star ratings, and seller replies for an Alibaba.com product. Takes a numeric product identifier or a product detail URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/reviews", "url": "1601725735477"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/reviews', {'url': '1601725735477'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/reviews", {
  "url": "1601725735477"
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
	result, err := c.Run(ctx, "alibaba-com/reviews", sandbase.Params{
		"url": "1601725735477",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |
| `filter` | string |  | Which reviews to keep: all (default), with_media (with photos or videos) or rating_5 to rating_1 (one star level).  |
| `company_id` | string |  | The seller's company ID, a digit string, as found in company_id on product_detail and search rows. On reviews it saves a lookup and answers 3 to 8 seconds sooner; on shop_reviews it goes with seller_id in place of…  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |

## Details

This endpoint returns paginated customer reviews for a specified Alibaba.com product. Each record contains review text, star rating, submission date, reviewer country code, and optional seller replies. Requests require a product URL or product ID, with optional filters for star rating, media presence, and seller company ID.

### Use cases

- Track buyer feedback and recurring quality complaints for competitor items.
- Evaluate supplier reliability by reading customer reviews and verification flags before placing wholesale orders.
- Analyze average customer satisfaction across different product categories.
- Archive customer ratings and seller responses for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1601725735477"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |
| `company_id` | string | No | The seller's company ID, a digit string, as found in company_id on product_detail and search rows. On reviews it saves a lookup and answers 3 to 8 seconds sooner; on shop_reviews it goes with seller_id in place of shop_id. |
| `filter` | string | No | Which reviews to keep: all (default), with_media (with photos or videos) or rating_5 to rating_1 (one star level). |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.AoXrQs8lsIg_dBf1l5J28L2wAdP6OdW8OboCsyjxVGTJnPYOOgq_teTiJ3Bzb3WYtD2ocyJ4a7yOrTDUpFFLEUzrN-4uKucP435-Omkl5mBP90aF0lhH6NQKX-I7nLqI9PSBw-m6c7qovowebFNYXiAhn...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "author_name": "B***n",
      "collected_at": "2026-12-27T09:02:05+00:00",
      "country_code": "US",
      "id": "6000083515122",
      "image_urls": [],
      "is_verified_purchase": false,
      "platform": "alibaba_intl",
      "posted_at": "2026-12-07T00:00:00+00:00",
      "product_id": "1601725735477",
      "product_image_url": "https://s.alicdn.com/@sc04/kf/Hdd66cc41eb35470793aa6199f90b9d57B.jpg",
      "product_price_label": "$0.69-0.77",
      "product_title": "Good Price for iPhone 18 Pro Max Magnetic Frosted Mobile Phone case for iPhone 17 16 15 14 13 12 Back Cover with Box for Samsung",
      "product_url": "https://www.alibaba.com/product-detail/Good-Price-for-iPhone-18-Pro_1601725735477.html",
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "seller_reply": "Thanks for your support. Hope we can have a long-term cooperation.",
      "seller_reply_at": "2026-12-07T00:00:00+00:00",
      "text": "same as usual my new supplier honest realizable and fast thanks again"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the product review. |
| `results[].product_id` | The numeric identifier of the product being reviewed. |
| `results[].rating` | The score assigned by the reviewer, on a scale of 1 to 5. |
| `results[].text` | The review text submitted by the buyer. |
| `results[].posted_at` | The timestamp indicating when the buyer submitted the review. |
| `results[].is_verified_purchase` | Indicates whether the platform confirmed the reviewer completed an order for the item. |
| `results[].country_code` | The two-letter country code of the reviewer. |
| `results[].seller_reply` | The public response text provided by the supplier, if available. |
| `next_page_token` | The pagination token to pass in subsequent requests to retrieve the next page of results. |

### Notes

- Accepts a product detail link or a numeric product ID in the url parameter.
- Supplying company_id avoids an internal lookup and reduces response latency by several seconds.
- Results return up to 20 reviews per page; supply next_page_token as page_token to fetch subsequent entries.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/reviews.json`](../../../catalog/models/alibaba-com/reviews.json) · Store page: https://www.sandbase.ai/model/alibaba-com/reviews
