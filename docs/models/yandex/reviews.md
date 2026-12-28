# Yandex Place Reviews API: pricing, parameters and code examples

`yandex/reviews` · data API · Yandex · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yandex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yandex%2Freviews#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List customer reviews, star ratings, and author details for locations on Yandex Maps using a place URL or business ID.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yandex%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yandex%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yandex/reviews", "url": "https://yandex.com/maps/org/tanuki/1036014863/reviews/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yandex/reviews', {'url': 'https://yandex.com/maps/org/tanuki/1036014863/reviews/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yandex/reviews", {
  "url": "https://yandex.com/maps/org/tanuki/1036014863/reviews/"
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
	result, err := c.Run(ctx, "yandex/reviews", sandbase.Params{
		"url": "https://yandex.com/maps/org/tanuki/1036014863/reviews/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yandex/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies a full Yandex Map place URL or a direct businessId string for the reviews action. This parameter does not accept Yandex Market product links.  |
| `sort` | string |  | Controls sorting order per Yandex action. Accepts relevance or distance for search; popular or top_rated for market; and newest (default), relevance, top_rated, or lowest_rated for reviews. Values cannot be used across…  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `language` | string |  | Sets the fallback interface language for Yandex actions, defaulting to ru for search and en for reviews. Explicitly passing lang on the search action overrides this parameter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns public reviews and rating scores for businesses listed on Yandex Maps. It requires a direct Yandex Map place URL or a business identifier string, with options to adjust sorting and language. Responses include review text, submission timestamps, author profile links, and owner replies.

### Use cases

- Monitor customer sentiment and feedback for local business branches.
- Aggregate star ratings and review volume to benchmark competitors on Yandex Maps.
- Track owner responses and unaddressed complaints across regional store locations.
- Extract review text and ratings for natural language processing and customer satisfaction analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yandex/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://yandex.com/maps/org/tanuki/1036014863/reviews/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies a full Yandex Map place URL or a direct businessId string for the reviews action. This parameter does not accept Yandex Market product links. |
| `language` | string | No | Sets the fallback interface language for Yandex actions, defaulting to ru for search and en for reviews. Explicitly passing lang on the search action overrides this parameter. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Controls sorting order per Yandex action. Accepts relevance or distance for search; popular or top_rated for market; and newest (default), relevance, top_rated, or lowest_rated for reviews. Values cannot be used across different actions. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.98nbXL-jId6DW75etGRZo7EarNUaVSJIChaGhigDtcm4U5gv9Dotek938dogjv921166bMy-IybnWVBxgfLKeeSTEzdAQorpEYvMv4U6wJUc1YGT2YbtgxaZqtRbFcfkBPwf2Dzn7ELA3TZ6pYB8BK8FI...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "yandex",
  "results": [
    {
      "author_avatar_url": "",
      "author_name": "Василий Николаевич",
      "business_id": "1036014863",
      "business_name": "Тануки",
      "business_rating": 5,
      "business_review_count": 13753,
      "comment_count": 0,
      "dislike_count": 0,
      "id": "EHSjlVMBrdSOO5bvE_hj_HnduSyb2gUBW",
      "language": "RU",
      "like_count": 0,
      "owner_reply": "",
      "platform": "yandex",
      "posted_at": "2026-12-27T12:38:25.100000+00:00",
      "rating": 5,
      "rating_scale": 5,
      "text": "Хорошее место, уютное , дают бесплатно чай!",
      "url": "https://yandex.com/maps/org/tanuki/1036014863/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the review. |
| `results[].author_name` | Display name of the user who submitted the review. |
| `results[].author_avatar_url` | URL to the review author's profile image. |
| `results[].rating` | Numeric rating score given by the reviewer. |
| `results[].text` | Full text content of the review. |
| `results[].posted_at` | Timestamp indicating when the review was submitted, formatted in ISO 8601. |
| `results[].business_id` | Identifier of the business on Yandex Maps. |
| `results[].owner_reply` | Text response from the business owner, if present. |
| `next_page_token` | Cursor token passed in subsequent requests to retrieve the next page of results. |

### Notes

- The url parameter accepts either a full Yandex Maps place link or a direct business ID string, but does not support Yandex Market product links.
- Pagination uses next_page_token, which remains valid for 24 hours and is omitted on the final page.
- Supported sort values are newest, relevance, top_rated, and lowest_rated.
- The limit parameter accepts integer values from 1 to 200, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yandex/reviews.json`](../../../catalog/models/yandex/reviews.json) · Store page: https://www.sandbase.ai/model/yandex/reviews
