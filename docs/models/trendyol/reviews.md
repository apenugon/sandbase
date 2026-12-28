# Trendyol Product Reviews API: pricing, parameters and code examples

`trendyol/reviews` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Freviews#inspect)

**Price:** $0.012646 per run in this example (actual price may vary) · **Modes:** sync

Retrieve buyer reviews, star ratings, and aggregate feedback metrics for a given Trendyol product URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012646 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012646)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/reviews", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/reviews', {'url': 'https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/reviews", {
  "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"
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
	result, err := c.Run(ctx, "trendyol/reviews", sandbase.Params{
		"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns customer feedback and rating statistics for a single Trendyol item, organized in the platform's recommended sort order. Results contain review text, individual star scores, reviewer identifiers, seller names, and overall rating distributions. Callers provide a product link or numeric product ID, along with an optional token to fetch additional pages.

### Use cases

- Analyze buyer sentiment and common feedback topics for specific catalog items.
- Monitor merchant fulfillment quality and customer satisfaction scores across sellers.
- Benchmark competitor product satisfaction and feature reception on Trendyol.
- Track shifts in star rating distributions and review volume over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 30,
  "next_page_token": "pt1.NgbOMjJ7hruylHVJDhZ9BrX869hEnSgJpWr_ier0ga3W-NG4K9iM3losRjhUAwBGXCP2PW5uVHprWrPIt9sgEjO0CDeVSXkubYQxgZUjVA_XxOV9NbDzPVYDMCFYj-1TA8fopv3GLaqlqxCIP815zKDmd...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "author_name": "**** ****",
      "average_rating": 4.3,
      "collected_at": "2026-12-27T08:46:01+00:00",
      "id": "497730833",
      "image_review_count": 1916,
      "image_urls": [],
      "is_elite": false,
      "is_influencer": false,
      "is_verified_purchase": true,
      "language": "tr",
      "like_count": 4,
      "platform": "trendyol",
      "posted_at": "2025-05-01T20:38:46+00:00",
      "product_id": "33126417",
      "rank": 1,
      "rating_distribution": {
        "1": 1308,
        "2": 498,
        "3": 1339,
        "4": 2602,
        "5": 11164
      },
      "rating_score": 5,
      "review_tags": [
        {
          "count": 8108,
          "name": "tümü"
        }
      ],
      "shop_id": "120843",
      "shop_name": "ONUR MARKET",
      "text": "Harika çok pratik başka markalara gereksiz para vermeye gerek yok mükemmelll aynı anda 2 tane aldım anneme ve kendime ikisinden de çok memnunum",
      "total_comment_count": 8108,
      "total_rating_count": 16911
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the review entry. |
| `results[].author_name` | Display name of the reviewer, masked by the platform for privacy. |
| `results[].rating_score` | Star rating awarded by the reviewer on a scale of 1 to 5. |
| `results[].text` | Commentary and feedback text submitted by the customer. |
| `results[].like_count` | Number of helpful votes received from other users. |
| `results[].posted_at` | Timestamp showing when the customer submitted the review. |
| `results[].shop_name` | Name of the merchant that sold the reviewed item. |
| `results[].rating_distribution` | Count of product ratings categorized by star rating from 1 to 5. |
| `results[].total_rating_count` | Overall count of star ratings submitted for the product. |
| `next_page_token` | Cursor string passed into page_token on subsequent calls to retrieve the next page. |

### Notes

- Accepts either a full Trendyol product link or a numeric product identifier.
- Delivers 30 reviews per page in Trendyol's default recommended order.
- To view subsequent pages, pass next_page_token back into the page_token parameter.

### Pricing

$0.012646 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/reviews.json`](../../../catalog/models/trendyol/reviews.json) · Store page: https://www.sandbase.ai/model/trendyol/reviews
