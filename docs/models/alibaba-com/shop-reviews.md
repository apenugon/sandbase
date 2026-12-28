# Alibaba.com Store Reviews API: pricing, parameters and code examples

`alibaba-com/shop-reviews` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fshop-reviews#inspect)

**Price:** $0.028791 per run in this example (actual price may vary) · **Modes:** sync

List customer reviews left for an Alibaba.com seller across all its products using a store domain, store link, or company and seller identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.028791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.028791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fshop-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fshop-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/shop-reviews", "shop_id": "gzsaiboro"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/shop-reviews', {'shop_id': 'gzsaiboro'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/shop-reviews", {
  "shop_id": "gzsaiboro"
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
	result, err := c.Run(ctx, "alibaba-com/shop-reviews", sandbase.Params{
		"shop_id": "gzsaiboro",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/shop-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `filter` | string |  | Which reviews to keep: all (default), with_media (with photos or videos) or rating_5 to rating_1 (one star level).  |
| `shop_id` | string |  | The seller's store subdomain, such as gzsaiboro for gzsaiboro.en.alibaba.com (a store at xxx.trustpass.alibaba.com is written xxx.trustpass), as found in shop_id on product and seller rows, or a store link. The numeric…  |
| `seller_id` | string |  | The seller's member ID, a digit string, as found in seller_id on product_detail and search rows; give it with company_id on shop_reviews.  |
| `company_id` | string |  | The seller's company ID, a digit string, as found in company_id on product_detail and search rows. On reviews it saves a lookup and answers 3 to 8 seconds sooner; on shop_reviews it goes with seller_id in place of…  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |

## Details

This endpoint returns paginated customer feedback submitted for an Alibaba.com store, with up to 20 entries per page. Each record contains the buyer's review text, star score, submission timestamp, author country, and associated product details such as title, URL, image, and price. Queries accept a store identifier subdomain or a combined company ID and seller ID.

### Use cases

- Audit supplier reliability by evaluating customer feedback trends across an entire catalog.
- Monitor buyer sentiment and quality control issues across various items from a specific manufacturer.
- Inspect customer-provided images and verification statuses to assess supplier trustworthiness.
- Analyze recent ratings to benchmark merchant responsiveness and delivery fulfillment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/shop-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": "gzsaiboro"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | No | The seller's company ID, a digit string, as found in company_id on product_detail and search rows. On reviews it saves a lookup and answers 3 to 8 seconds sooner; on shop_reviews it goes with seller_id in place of shop_id. |
| `filter` | string | No | Which reviews to keep: all (default), with_media (with photos or videos) or rating_5 to rating_1 (one star level). |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |
| `seller_id` | string | No | The seller's member ID, a digit string, as found in seller_id on product_detail and search rows; give it with company_id on shop_reviews. |
| `shop_id` | string | No | The seller's store subdomain, such as gzsaiboro for gzsaiboro.en.alibaba.com (a store at xxx.trustpass.alibaba.com is written xxx.trustpass), as found in shop_id on product and seller rows, or a store link. The numeric company_id is not accepted here. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_reviews",
  "count": 20,
  "next_page_token": "pt1.oUo8S8WYjGgDY_6ARZ_Ynbo0BRnM02vAt3C93A3Zu5e3ExMmjBDJ-m9gpAuUx4KoYl3HFLUpiwxNeBag5a_anRNgFaeIDQQLIP7_r-wN_XSxj-HthRSOnljzWABkGBBS1vd_pE1113xKWV_MSIKg7NVkz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "author_name": "W***i",
      "collected_at": "2026-12-27T09:02:13+00:00",
      "country_code": "US",
      "id": "6000084004289",
      "image_urls": [],
      "is_verified_purchase": false,
      "platform": "alibaba_intl",
      "posted_at": "2026-12-18T00:00:00+00:00",
      "product_id": "1600944751893",
      "product_image_url": "https://s.alicdn.com/@sc04/kf/Haf5a3e5d8f0e4b79bae0de60aaed2e78N.jpg",
      "product_price_label": "$0.56-0.70",
      "product_title": "Magnetic Phone case for iPhone 16 17 18 Pro Customize Design Wireless Charging Cell Phone case for iPhone 16 15 14 13 12 11",
      "product_url": "https://www.alibaba.com/product-detail/Magnetic-Phone-case-for-iPhone-16_1600944751893.html",
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "text": "Quick reply and on-time delivery. Reliable supplier."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string to provide as page_token in the subsequent request to fetch the next page of results. |
| `results[].id` | Unique numeric identifier for the store review. |
| `results[].author_name` | Masked display name of the customer who posted the review. |
| `results[].country_code` | Two-letter ISO country code of the reviewer. |
| `results[].rating` | Numeric score given by the reviewer, on a scale from 1 to 5. |
| `results[].text` | Feedback message written by the reviewer. |
| `results[].posted_at` | Timestamp indicating when the review was submitted. |
| `results[].product_id` | Unique numeric identifier of the reviewed item. |
| `results[].product_title` | Full title of the product associated with the review. |
| `results[].product_price_label` | Displayed price or price range of the product at the time of data collection. |

### Notes

- Identify the store using either shop_id (subdomain or URL) or by providing both company_id and seller_id.
- Pagination returns 20 items per page; pass the returned next_page_token value into page_token to retrieve subsequent pages.
- Results can be narrowed using the filter parameter to target specific star ratings or only reviews with media.

### Pricing

$0.028791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/shop-reviews.json`](../../../catalog/models/alibaba-com/shop-reviews.json) · Store page: https://www.sandbase.ai/model/alibaba-com/shop-reviews
