# Wildberries Product Reviews API: pricing, parameters and code examples

`wildberries/reviews` · data API · Wildberries · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wildberries.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wildberries%2Freviews#inspect)

**Price:** $0.007249 per run in this example (actual price may vary) · **Modes:** sync

List customer reviews for a Wildberries item using its product identifier or URL. Returns review scores, text feedback, pros and cons, variant selections, and helpfulness counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wildberries/reviews", "product_id": "146972802"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wildberries/reviews', {'product_id': '146972802'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wildberries/reviews", {
  "product_id": "146972802"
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
	result, err := c.Run(ctx, "wildberries/reviews", sandbase.Params{
		"product_id": "146972802",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wildberries/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: newest (default), oldest, rating_desc, rating_asc or helpful.  |
| `rating` | integer |  | Only reviews with this many stars, 1 to 5.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `product_id` | string | yes | Product number, such as 146972802, or the product's wildberries.ru link.  |

## Details

This endpoint returns buyer reviews for a specific product listed on Wildberries. Requests require a product ID or product URL and support optional filters for star ratings and sorting methods. Each page provides up to 20 review entries with pagination tokens for retrieving additional pages.

### Use cases

- Analyze common customer complaints and positive feedback for competitor products.
- Track sizing accuracy and fit feedback across different apparel product variants.
- Monitor newly posted customer ratings to identify quality issues quickly.
- Extract reviews filtered by low star scores to identify opportunities for item improvements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wildberries/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "146972802"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Product number, such as 146972802, or the product's wildberries.ru link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `rating` | integer | No | Only reviews with this many stars, 1 to 5. |
| `sort` | string | No | Order: newest (default), oldest, rating_desc, rating_asc or helpful. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.jqFDIfJbQiPTXolCGmBP2ns78BUokSVVBElf2suyFBxVT_1x5wWXUdJ96uJR2asTW8YFygbBUlWsa_fS5qdzsieYm90ZaH4jp50an_iJlaDfzCksRh-gXJr2Ih8P_ghJB1-3vPk4YtXVjmY7Pzwk6N6HQ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "wildberries",
  "results": [
    {
      "author_country": "ru",
      "author_name": "Елена",
      "color": "Изумрудный, черный, синий",
      "helpful_count": 0,
      "platform": "wildberries",
      "posted_at": "2026-12-05T13:57:43.307000+00:00",
      "product_id": "237040982",
      "rating": 3,
      "rating_scale": 5,
      "review_id": "RtNeK1j2odw5XLA5FCGC",
      "size": "56-58",
      "text": "Мне не очень нравится, тянется материал,",
      "total_count": 94993,
      "unhelpful_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of review records returned in the current page. |
| `next_page_token` | Cursor string to pass into the page_token parameter on the next call. |
| `pagination.has_more` | Boolean indicator showing if more review pages exist. |
| `results[].review_id` | Unique identifier for the individual product review. |
| `results[].rating` | Numeric score assigned to the item by the customer, usually from 1 to 5. |
| `results[].posted_at` | Timestamp marking when the review was submitted in ISO 8601 format. |
| `results[].text` | Primary text feedback submitted by the reviewer. |
| `results[].text_positive` | Positive aspects or pros noted separately by the reviewer. |
| `results[].text_negative` | Negative aspects or cons noted separately by the reviewer. |
| `results[].color` | Color variation of the specific item variant examined by the reviewer. |

### Notes

- The product_id parameter accepts either the numeric Wildberries catalog ID or a wildberries.ru product link.
- Pagination returns up to 20 reviews per call; pass next_page_token as page_token with unchanged parameters to retrieve the next set.
- The rating parameter can filter results to a specific score between 1 and 5.
- Results can be sorted by newest, oldest, rating_desc, rating_asc, or helpful.

### Pricing

$0.007249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wildberries/reviews.json`](../../../catalog/models/wildberries/reviews.json) · Store page: https://www.sandbase.ai/model/wildberries/reviews
