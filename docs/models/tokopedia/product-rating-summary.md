# Tokopedia Product Rating Breakdown API: pricing, parameters and code examples

`tokopedia/product-rating-summary` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fproduct-rating-summary#inspect)

**Price:** $0.004041 per run in this example (actual price may vary) · **Modes:** sync

Get aggregate rating scores and review distributions for a Tokopedia item using its product identifier. The response includes star breakdowns, review media counts, and category topic scores.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004041 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004041)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fproduct-rating-summary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fproduct-rating-summary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/product-rating-summary", "product_id": "100520424370"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/product-rating-summary', {'product_id': '100520424370'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/product-rating-summary", {
  "product_id": "100520424370"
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
	result, err := c.Run(ctx, "tokopedia/product-rating-summary", sandbase.Params{
		"product_id": "100520424370",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/product-rating-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | A product number such as 100520424370, the id on product rows.  |

## Details

This endpoint delivers comprehensive rating statistics for a Tokopedia product listing. It returns overall average scores, detailed counts and percentages for each star rating, media review counts, and topic scores such as product quality and packaging. A single product identifier is required as input.

### Use cases

- Evaluate buyer satisfaction trends across quality, packaging, and delivery topics.
- Compare star rating distributions against competing products in the same category.
- Track the proportion of customer feedback that includes photos over time.
- Flag listings experiencing increases in low-star rating percentages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/product-rating-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "100520424370"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | A product number such as 100520424370, the id on product rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_rating_summary",
  "platform": "tokopedia",
  "results": {
    "collected_at": "2026-12-27T08:45:45+00:00",
    "image_review_count": 18841,
    "keywords": [],
    "parent_product_id": "100520058532",
    "platform": "tokopedia",
    "product_id": "100520424370",
    "rating_distribution": [
      {
        "formatted_count": "84,5 rb",
        "percentage": 83.67,
        "rate": 5,
        "review_count": 84594
      }
    ],
    "rating_score": 4.7,
    "text_and_image_count": 45550,
    "topics": [
      {
        "rating_score": 4.6,
        "review_count": 37132,
        "topic": "Kualitas Barang"
      }
    ],
    "total_rating_count": 101104
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.product_id` | The unique numeric identifier of the product. |
| `results.rating_score` | The overall average rating score for the item on a five-point scale. |
| `results.total_rating_count` | The total number of user ratings recorded for the listing. |
| `results.image_review_count` | The total number of user reviews that include submitted images. |
| `results.rating_distribution[].rate` | The star rating level, from 1 to 5. |
| `results.rating_distribution[].review_count` | The total count of reviews assigned to this star rating level. |
| `results.rating_distribution[].percentage` | The percentage share of all ratings that fall into this star level. |
| `results.topics[].topic` | The category analyzed from feedback, such as item quality or seller service. |
| `results.topics[].rating_score` | The average rating score associated with the specific topic. |

### Notes

- The product_id parameter must be passed as a string matching the numerical item ID on Tokopedia.
- This endpoint returns aggregated metrics and topic scores rather than individual review entries.
- The topics array contains scores for categories that have gathered sufficient feedback volume.

### Pricing

$0.004041 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/product-rating-summary.json`](../../../catalog/models/tokopedia/product-rating-summary.json) · Store page: https://www.sandbase.ai/model/tokopedia/product-rating-summary
