# Weidian Product Reviews API: pricing, parameters and code examples

`weidian/reviews` · data API · Weidian · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weidian.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weidian%2Freviews#inspect)

**Price:** $0.029646 per run in this example (actual price may vary) · **Modes:** sync

List customer reviews for a specific Weidian item using its product ID or product URL. Returns review text, star ratings, user photos, buyer details, and chosen item variants.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.029646 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.029646)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weidian%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weidian%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weidian/reviews", "item_id": "2586205997"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weidian/reviews', {'item_id': '2586205997'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weidian/reviews", {
  "item_id": "2586205997"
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
	result, err := c.Run(ctx, "weidian/reviews", sandbase.Params{
		"item_id": "2586205997",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weidian/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string | yes | Product number, such as 2586205997, or the product's weidian.com link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `review_type` | string |  | Which reviews: all (default), positive, neutral, negative, with_image or follow_up (added later by the buyer).  |

## Details

This endpoint retrieves buyer reviews for a single product listed on Weidian. It requires an item ID or product link, with optional filters for review sentiments, photo attachments, or follow-up feedback. Results return up to 20 reviews per page alongside pagination tokens for subsequent calls.

### Use cases

- Monitor customer satisfaction and feedback trends for competitors on Weidian.
- Extract user images to inspect actual product quality and packaging.
- Analyze negative or neutral feedback to identify recurring product defects.
- Track customer sentiment across specific product variants and options.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weidian/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "2586205997"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | Product number, such as 2586205997, or the product's weidian.com link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `review_type` | string | No | Which reviews: all (default), positive, neutral, negative, with_image or follow_up (added later by the buyer). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.c0pUQ5wxax5VQAfwt8wKtChTua90S6pbeAi0XVdSNEQwTOVBq9w6gXeLB6kA4X3LIgY2v3xg_ri2G4goqL58M47s1hEcpV2Qb1GFaNHPMJu-YxR_E6rBgG2F29aOzyc-kfPYSLS2EuKci2SogTOBlEwUe...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "weidian",
  "results": [
    {
      "author_level": 1,
      "author_name": "微店用户",
      "collected_at": "2026-12-27T16:47:06+08:00",
      "image_urls": [],
      "item_id": "2586205997",
      "platform": "weidian",
      "posted_at": "2026-11-24T16:37:00+08:00",
      "rank": 1,
      "rating": 5,
      "rating_scale": 5,
      "review_id": "6845009537",
      "sku_text": "提装（一提三包）",
      "text": "多次回购了，加厚的就是舒服。"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].review_id` | Unique identifier for the customer review. |
| `results[].author_name` | Display name of the user who submitted the review. |
| `results[].author_level` | Account level of the reviewer. |
| `results[].rating` | Numeric rating score given by the buyer. |
| `results[].text` | Comment text provided by the buyer. |
| `results[].sku_text` | Description of the specific product option chosen by the buyer. |
| `results[].image_urls[]` | Direct URLs to buyer-uploaded photos attached to the review. |
| `results[].posted_at` | Timestamp indicating when the review was submitted. |
| `next_page_token` | Pagination token required to fetch the next set of reviews. |
| `pagination.has_more` | Boolean flag indicating whether more review pages are available. |

### Notes

- Accepts either a numerical product ID string or a full weidian.com product URL in the item_id parameter.
- Omit page_token for the first request, then pass the returned next_page_token to fetch each following page.
- Filter results using review_type with all, positive, neutral, negative, with_image, or follow_up.
- Responses return up to 20 reviews per request, and the final page contains no next_page_token.

### Pricing

$0.029646 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weidian/reviews.json`](../../../catalog/models/weidian/reviews.json) · Store page: https://www.sandbase.ai/model/weidian/reviews
