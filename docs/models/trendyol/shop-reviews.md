# Trendyol Store Service Ratings API: pricing, parameters and code examples

`trendyol/shop-reviews` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-reviews#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

Retrieve buyer ratings and reviews for a Trendyol store's customer service and delivery performance using a store ID or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fshop-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fshop-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/shop-reviews", "shop": "968"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/shop-reviews', {'shop': '968'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/shop-reviews", {
  "shop": "968"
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
	result, err := c.Run(ctx, "trendyol/shop-reviews", sandbase.Params{
		"shop": "968",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/shop-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns buyer reviews evaluating seller service and cargo handling for a specific Trendyol merchant. Each entry contains service and shipping scores out of five, selected feedback reason tags, text comments, delivery dates, and store-level rating distributions. A store ID or store URL is required to fetch results.

### Use cases

- Track shipping reliability and delivery satisfaction metrics for competitor stores.
- Extract customer feedback reasons to identify common logistics problems such as package damage or delays.
- Monitor overall merchant score trends and star rating distributions over time.
- Analyze customer feedback regarding merchant accuracy, packaging quality, and order fulfillment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/shop-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "968"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_reviews",
  "count": 20,
  "next_page_token": "pt1.Qc4iCwMiK38nU15EAknca5Q6QHzfVTDG2agk56PTZRa5Kkiw6FhwVMjvLANtSr_y4vnCpZlcc52h0DjF7eW9G8W4Jl45EMGzI4CFY_gxX4IPpYSZV2kElNWTKTozoBXW3w_D5pYcIcVyMb1SUxCX4vTPI...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "trendyol",
  "results": [
    {
      "author_name": "I** P**",
      "average_cargo_rating": 4.49,
      "average_seller_rating": 4.13,
      "cargo_rating_distribution": {
        "1": 7979,
        "2": 1279,
        "3": 3091,
        "4": 7884,
        "5": 78182
      },
      "cargo_rating_score": 5,
      "cargo_reasons": [
        "DELIVERY_TIME_POSITIVE"
      ],
      "collected_at": "2026-12-27T08:46:19+00:00",
      "delivered_at": "2026-12-19T08:43:04+00:00",
      "edited_at": "2026-12-27T07:52:04+00:00",
      "id": "11191580861",
      "platform": "trendyol",
      "posted_at": "2026-12-27T07:52:03+00:00",
      "product_image_urls": [
        "https://cdn.dsmcdn.com/ty1965/prod/QC_PREP/20260929/16/6a87c597-eba7-3710-90e0-07caa7278044/1_org_zoom.jpg"
      ],
      "rank": 1,
      "seller_rating_distribution": {
        "1": 15921,
        "2": 2387,
        "3": 3859,
        "4": 7116,
        "5": 69132
      },
      "seller_rating_score": 5,
      "seller_reasons": [
        "DELIVERY_TIME_POSITIVE"
      ],
      "shop_id": "968",
      "text": "Απίστευτα γρήγορη παράδοση και προϊόν που ανταποκρίνεται στην περιγραφή",
      "total_cargo_rating_count": 98415,
      "total_seller_rating_count": 98415
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].seller_rating_score` | Numerical score from 1 to 5 assigned by the buyer to the store service. |
| `results[].cargo_rating_score` | Numerical score from 1 to 5 assigned by the buyer to the shipping and delivery. |
| `results[].seller_reasons[]` | Predefined category tags selected by the buyer regarding seller performance. |
| `results[].cargo_reasons[]` | Predefined category tags selected by the buyer regarding parcel transit and delivery. |
| `results[].text` | Written feedback comment left by the buyer. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the review was posted. |
| `results[].delivered_at` | ISO 8601 timestamp indicating when the parcel was delivered. |
| `results[].seller_rating_distribution` | Breakdown of total store ratings received across each star level from 1 to 5. |
| `next_page_token` | Pagination token to pass into the next request to fetch the subsequent set of reviews. |

### Notes

- The shop parameter accepts either a numeric store ID or a full Trendyol store link containing -m- or mid=.
- Results return 20 reviews per page.
- To access subsequent pages, pass next_page_token into page_token while keeping the shop parameter identical.
- The final page of results omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/shop-reviews.json`](../../../catalog/models/trendyol/shop-reviews.json) · Store page: https://www.sandbase.ai/model/trendyol/shop-reviews
