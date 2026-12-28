# JD.com Product Review Summary API: pricing, parameters and code examples

`jd/product-review-overview` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fproduct-review-overview#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get aggregate review metrics, rating scores, and feedback volume labels for a JD.com product using its item ID or page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fproduct-review-overview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fproduct-review-overview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/product-review-overview", "item_id": "https://item.jd.com/100054567028.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/product-review-overview', {'item_id': 'https://item.jd.com/100054567028.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/product-review-overview", {
  "item_id": "https://item.jd.com/100054567028.html"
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
	result, err := c.Run(ctx, "jd/product-review-overview", sandbase.Params{
		"item_id": "https://item.jd.com/100054567028.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/product-review-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string | yes | The JD.com product: its numeric ID or https://item.jd.com/<digits>.html without a query or fragment. A product that does not exist or has no reviews comes back with counts of 0.  |

## Details

This endpoint provides high-level review statistics for a JD.com item, including positive, neutral, and negative rating percentages alongside overall review counts. It requires a single numeric item ID or a complete product URL. Non-existent items or products without feedback return count fields with zero values.

### Use cases

- Track customer satisfaction trends and positive feedback percentages for specific JD.com items.
- Benchmark review volumes and ratings against direct competitor listings.
- Display summarized review metrics and badge counts on external catalog pages.
- Filter catalog items by overall rating score to identify low-performing stock.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/product-review-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "https://item.jd.com/100054567028.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | The JD.com product: its numeric ID or https://item.jd.com/<digits>.html without a query or fragment. A product that does not exist or has no reviews comes back with counts of 0. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_review_overview",
  "platform": "jd",
  "results": {
    "bad_count_label": "1000+",
    "bad_rate": 0.3,
    "collected_at": "2026-12-27T14:53:24+00:00",
    "default_good_count_label": "100万+",
    "followup_count_label": "2000+",
    "good_count_label": "20万+",
    "good_rate": 99,
    "image_count_label": "2万+",
    "item_id": "100054567028",
    "neutral_count_label": "2000+",
    "neutral_rate": 0.7,
    "platform": "jd",
    "rating": 5,
    "rating_scale": 5,
    "total_count_label": "200万+",
    "url": "https://item.jd.com/100054567028.html",
    "video_count_label": "1000+"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.item_id` | Numeric identifier of the JD.com product. |
| `results.rating` | Overall customer rating score evaluated against the rating scale. |
| `results.good_rate` | Percentage of reviews classified as positive. |
| `results.neutral_rate` | Percentage of reviews classified as neutral. |
| `results.bad_rate` | Percentage of reviews classified as negative. |
| `results.total_count_label` | Display label showing the total count of reviews as presented on JD.com. |
| `results.good_count_label` | Display label showing the total number of positive reviews. |
| `results.image_count_label` | Display label showing the number of reviews that include product images. |
| `results.collected_at` | Timestamp indicating when the review metrics were retrieved. |

### Notes

- Provide either a numeric ID or a standard URL in the format https://item.jd.com/<digits>.html without query parameters or URL fragments.
- Review counts are formatted as strings matching JD.com site labels (such as Chinese numeral abbreviations) rather than raw numbers.
- Products that do not exist or have no buyer feedback return counts equal to zero.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/product-review-overview.json`](../../../catalog/models/jd/product-review-overview.json) · Store page: https://www.sandbase.ai/model/jd/product-review-overview
