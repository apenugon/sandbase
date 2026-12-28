# Amazon Seller Reviews API: pricing, parameters and code examples

`amazon/seller-reviews` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fseller-reviews#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

List customer feedback entries and ratings for an Amazon US merchant using a seller ID. Results return newest first with up to five entries per page.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fseller-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fseller-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/seller-reviews", "seller_id": "A22FR1QUP6EAFM"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/seller-reviews', {'seller_id': 'A22FR1QUP6EAFM'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/seller-reviews", {
  "seller_id": "A22FR1QUP6EAFM"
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
	result, err := c.Run(ctx, "amazon/seller-reviews", sandbase.Params{
		"seller_id": "A22FR1QUP6EAFM",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/seller-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seller_id` | string | yes | An Amazon US seller ID such as A22FR1QUP6EAFM: the seller_id returned by profile or product_offers, or the string after seller= in a seller page link; the link itself also works.  |
| `page_token` | string |  | Page token for seller_reviews. Leave it out for the first page; when the response has next_page_token, pass it back unchanged as page_token, with seller_id unchanged. 5 rows per page, up to 20 pages; each page counts…  |

## Details

This endpoint returns buyer feedback entries, ratings, submission dates, and suppression flags for an Amazon US merchant. You supply a seller ID or seller URL, with an optional pagination token for subsequent pages. Each page provides five feedback records up to a maximum of 20 pages.

### Use cases

- Track competitor merchant ratings and buyer sentiment trends over time.
- Audit low ratings to identify recurring order fulfillment or product defects.
- Monitor feedback suppression status across individual merchant profiles.
- Assess third-party seller reliability before establishing distributor partnerships.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/seller-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "A22FR1QUP6EAFM"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | An Amazon US seller ID such as A22FR1QUP6EAFM: the seller_id returned by profile or product_offers, or the string after seller= in a seller page link; the link itself also works. |
| `page_token` | string | No | Page token for seller_reviews. Leave it out for the first page; when the response has next_page_token, pass it back unchanged as page_token, with seller_id unchanged. 5 rows per page, up to 20 pages; each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_reviews",
  "count": 5,
  "next_page_token": "pt1.hn0QW1PEEJQR1KOKvGCQvapdyM3zPTTLX-fSt9kQ-WyRiPRqD74Kckqt4EmLN4P0SOpJhvBDufNZ-3U9GlTJiyLR4w2KdV1AMf8aabMnQB4kaGMmn7wLrFAnp-ULmkRjYCbPQgJ2J40oYTd7J84JgBvjB...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "amazon",
  "results": [
    {
      "author_name": "Michele Minkiewicz",
      "collected_at": "2026-12-27T14:46:50+00:00",
      "id": "ac5613fdd6c23061",
      "is_suppressed": false,
      "platform": "amazon",
      "posted_at": "2026-12-21T00:00:00+00:00",
      "rating": 5,
      "rating_scale": 5,
      "seller_id": "A22FR1QUP6EAFM",
      "text": "This was exactly what I expected"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to pass as page_token in the next request to fetch subsequent entries. |
| `pagination.has_more` | Indicates whether additional feedback pages are available. |
| `results[].id` | Unique identifier for the feedback entry. |
| `results[].author_name` | Display name of the customer who submitted the review. |
| `results[].posted_at` | Timestamp marking when the customer left the feedback. |
| `results[].rating` | Numeric score assigned by the reviewer. |
| `results[].is_suppressed` | Indicates whether Amazon suppressed the feedback entry. |
| `results[].text` | Text content of the customer feedback. |

### Notes

- Input seller_id accepts an Amazon US seller ID or a complete Amazon seller profile URL.
- Pagination delivers five records per page for up to 20 total pages using next_page_token.
- Unknown seller IDs or sellers with zero feedback return an empty results list.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/seller-reviews.json`](../../../catalog/models/amazon/seller-reviews.json) · Store page: https://www.sandbase.ai/model/amazon/seller-reviews
