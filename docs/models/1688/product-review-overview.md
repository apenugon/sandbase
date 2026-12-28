# 1688 Product Review Summary API: pricing, parameters and code examples

`1688/product-review-overview` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fproduct-review-overview#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Get aggregated customer review metrics, ratings, and category counts for a 1688 product using its URL or offer ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fproduct-review-overview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fproduct-review-overview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/product-review-overview", "url": "https://detail.1688.com/offer/873514490218.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/product-review-overview', {'url': 'https://detail.1688.com/offer/873514490218.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/product-review-overview", {
  "url": "https://detail.1688.com/offer/873514490218.html"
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
	result, err := c.Run(ctx, "1688/product-review-overview", sandbase.Params{
		"url": "https://detail.1688.com/offer/873514490218.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/product-review-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The 1688 product: a product link on detail.1688.com or m.1688.com, share text with exactly one such link, or the numeric offerId, as on product_detail.  |
| `seller_login_id` | string |  | The seller's 1688 login name (may be Chinese), the seller_login_id on factory and product rows; optional.  |

## Details

This endpoint returns review statistics for a designated 1688 item, including overall rating scores, positive feedback percentages, and review tab distributions. It requires a product URL, share text, or numeric offer ID, with an optional seller login identifier.

### Use cases

- Evaluate buyer satisfaction rates before placing bulk supplier orders.
- Monitor shifts in average ratings and positive review percentages over time.
- Inspect the availability of detailed reviews with photos versus plain text feedback.
- Verify whether a product's feedback score incorporates reviews imported from Taobao.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/product-review-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://detail.1688.com/offer/873514490218.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The 1688 product: a product link on detail.1688.com or m.1688.com, share text with exactly one such link, or the numeric offerId, as on product_detail. |
| `seller_login_id` | string | No | The seller's 1688 login name (may be Chinese), the seller_login_id on factory and product rows; optional. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_review_overview",
  "platform": "alibaba1688",
  "results": {
    "collected_at": "2026-12-27T14:44:58+00:00",
    "good_rate": 95.2,
    "mixed_with_taobao": false,
    "platform": "1688",
    "rating": 4.7,
    "rating_scale": 5,
    "system_review_count": 0,
    "tabs": [
      {
        "count": 21,
        "filter": "all",
        "name": "全部"
      }
    ],
    "total": 21
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.total` | Total count of reviews recorded for the product. |
| `results.rating` | Average customer rating score. |
| `results.rating_scale` | Maximum possible score for the product rating. |
| `results.good_rate` | Percentage of positive reviews received by the item. |
| `results.mixed_with_taobao` | Indicates whether the review statistics include feedback imported from Taobao. |
| `results.system_review_count` | Number of automated default reviews generated by the platform. |
| `results.tabs[].name` | Display label for the review category tab. |
| `results.tabs[].count` | Total number of reviews listed under the category tab. |
| `results.tabs[].filter` | Filter key representing the review category. |
| `results.collected_at` | Timestamp marking when the review summary was retrieved. |

### Notes

- The url parameter accepts full links from detail.1688.com or m.1688.com, share text containing a link, or standalone numeric offer IDs.
- The seller_login_id parameter is optional and accepts the merchant's 1688 account handle.
- Category tabs return counts for subsets such as all reviews, text-only reviews, and reviews with images.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/product-review-overview.json`](../../../catalog/models/1688/product-review-overview.json) · Store page: https://www.sandbase.ai/model/1688/product-review-overview
