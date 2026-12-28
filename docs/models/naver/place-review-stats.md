# Naver Place Review Stats API: pricing, parameters and code examples

`naver/place-review-stats` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fplace-review-stats#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Aggregate review signals for one place without paging the feed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-review-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-review-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/place-review-stats", "place_id": "1501340733"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/place-review-stats', {'place_id': '1501340733'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/place-review-stats", {
  "place_id": "1501340733"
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
	result, err := c.Run(ctx, "naver/place-review-stats", sandbase.Params{
		"place_id": "1501340733",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/place-review-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `place_id` | string | yes | Naver Place business id. Pattern: ^[0-9]{1,20}$.  |
| `business_type` | string |  | Place vertical (place works for every business). Pattern: ^[a-z]{1,30}$.  |

## Details

The Naver Place Review Stats API returns aggregated visitor review metrics for a specific business location, including ratings, star rating distributions, and counts of image reviews and reviewers. It also provides aggregated breakdowns of popular menu mentions, sentiment themes, and user-voted keyword tags. Requests require a numeric Naver Place ID and optionally accept a business type identifier.

### Use cases

- Monitor overall customer satisfaction and rating trends for a single venue without fetching the full review text feed.
- Identify top-rated dishes and menu items by analyzing customer mention counts in visitor reviews.
- Track venue strengths such as taste, service, or cost performance using standardized keyword voting tallies.
- Benchmark a location's review volume, photo density, and star distribution against competitor profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/place-review-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": "1501340733"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_type` | string | No | Place vertical (place works for every business). Pattern: ^[a-z]{1,30}$. |
| `place_id` | string | Yes | Naver Place business id. Pattern: ^[0-9]{1,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author_count": 391,
  "average_rating": 4.97,
  "business_type": "place",
  "image_review_count": 386,
  "menus": [
    {
      "code": "고기",
      "count": 289,
      "label": "고기"
    }
  ],
  "name": null,
  "observed_at_ms": 1798333145664,
  "place_id": "1501340733",
  "rating_count": 825,
  "rating_reviews_total": 37,
  "source_url": "https://pcmap.place.naver.com/place/1501340733/review/visitor",
  "star_distribution": [
    {
      "count": 0,
      "score": "0.5"
    }
  ],
  "themes": [
    {
      "code": "taste",
      "count": 496,
      "label": "맛"
    }
  ],
  "visitor_reviews_total": 825,
  "voted_keywords": {
    "details": [
      {
        "category": null,
        "code": "food_good",
        "count": 632,
        "display_name": "음식이 맛있어요",
        "icon_code": "face_savoring_food",
        "previous_rank": null
      }
    ],
    "review_count": 815,
    "total_count": 3464,
    "user_count": 721
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `average_rating` | The overall average visitor star rating as a decimal score. |
| `rating_reviews_total` | Total number of reviews that included a star rating score. |
| `visitor_reviews_total` | Total count of all submitted visitor reviews for the business. |
| `image_review_count` | The number of reviews that contain uploaded photographs. |
| `star_distribution[].score` | The rating score bucket, formatted as a decimal string such as '0.5' or '1.0'. |
| `menus[].count` | The number of times this specific menu item was explicitly tagged or mentioned in visitor reviews. |
| `themes[].label` | The Korean text label describing the review category, such as taste or service. |
| `voted_keywords.details[].display_name` | The human-readable label for the 'What I liked' keyword selected by reviewers. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the statistics were captured. |

### Notes

- The `place_id` parameter must be a numeric string up to 20 digits, while `business_type` defaults to 'place' and accepts lowercase strings up to 30 characters.
- Keyword voting metrics under `voted_keywords` separate the number of contributing reviewers (`user_count`) from the total selected tags (`total_count`).
- To read full review text or inspect individual reviewer comments, query [naver/place-visitor-reviews](/apis/naver/place-visitor-reviews), or use [naver/place-photos](/apis/naver/place-photos) to view submitted media.
- Data comes from Naver Place and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/place-review-stats.json`](../../../catalog/models/naver/place-review-stats.json) · Store page: https://www.sandbase.ai/model/naver/place-review-stats
