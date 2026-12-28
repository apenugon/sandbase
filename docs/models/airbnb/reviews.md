# Airbnb Listing Reviews API: pricing, parameters and code examples

`airbnb/reviews` · data API · Airbnb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/airbnb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=airbnb%2Freviews#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List guest reviews, ratings, reviewer names, and timestamps for an Airbnb listing URL or property ID.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "airbnb/reviews", "url": "https://www.airbnb.com/rooms/12937"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('airbnb/reviews', {'url': 'https://www.airbnb.com/rooms/12937'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("airbnb/reviews", {
  "url": "https://www.airbnb.com/rooms/12937"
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
	result, err := c.Run(ctx, "airbnb/reviews", sandbase.Params{
		"url": "https://www.airbnb.com/rooms/12937",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/airbnb/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host…  |
| `lang` | string |  | Specifies the language and region combination using compact codes such as enus for en-US, zhcn for zh-CN, or jajp for ja-JP. Pass one of the exact listed allowed values rather than generic two-letter language codes…  |
| `sort` | string |  | Sorts guest reviews by newest (default), relevance, or top_rated. This parameter applies only to review order, not listing prices.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `since` | string |  | Sets a YYYY-MM-DD start date with action-dependent scope: for reviews, it sets the starting review date; for calendar, it sets the date window start and overrides start_date and check_in.  |
| `locale` | string |  | Sets the Airbnb page display locale (default en-US), such as en-US or zh-CN. Do not pass locale alongside lang; lang takes precedence and overrides the language selection. This parameter does not filter reviews by…  |

## Details

This endpoint returns guest reviews and ratings for a specified Airbnb property. Users supply an Airbnb property URL or ID, with optional filters for language, sort order, start date, and result limits. The output provides review text, submission timestamps, star scores, and author names.

### Use cases

- Analyze guest sentiment and recurring feedback across competitor listings.
- Track historical review ratings over time for vacation rental properties.
- Extract guest commentary to evaluate host responsiveness and unit cleanliness.
- Aggregate multilingual reviews to evaluate international traveler experiences.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/airbnb/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.airbnb.com/rooms/12937"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host identifiers are not interchangeable. |
| `lang` | string | No | Specifies the language and region combination using compact codes such as enus for en-US, zhcn for zh-CN, or jajp for ja-JP. Pass one of the exact listed allowed values rather than generic two-letter language codes like en. |
| `locale` | string | No | Sets the Airbnb page display locale (default en-US), such as en-US or zh-CN. Do not pass locale alongside lang; lang takes precedence and overrides the language selection. This parameter does not filter reviews by reviewer nationality. |
| `since` | string | No | Sets a YYYY-MM-DD start date with action-dependent scope: for reviews, it sets the starting review date; for calendar, it sets the date window start and overrides start_date and check_in. |
| `sort` | string | No | Sorts guest reviews by newest (default), relevance, or top_rated. This parameter applies only to review order, not listing prices. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "platform": "airbnb",
  "results": [
    {
      "author_name": "José Guillermo",
      "id": "1843563999162147297",
      "language": "es",
      "platform": "airbnb",
      "posted_at": "2026-12-18T15:12:34+00:00",
      "rating": 5,
      "rating_scale": 5,
      "text": "Orestes es un excelente anfitrión. Su apoyo incondicional incluso antes de la fecha de ingreso fue fabuloso. La ubicación ni hablar todo está cerca a unas cu...",
      "url": "https://www.airbnb.com/rooms/12937"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of review records returned in the current response. |
| `results[]` | List of guest review objects for the listing. |
| `results[].author_name` | Name of the guest who submitted the review. |
| `results[].id` | Unique identifier for the review. |
| `results[].language` | Two-letter language code of the review text. |
| `results[].posted_at` | ISO 8601 timestamp showing when the review was submitted. |
| `results[].rating` | Numerical score assigned by the reviewer. |
| `results[].text` | Full text content of the review. |

### Notes

- The `url` parameter accepts either a full property URL containing `/rooms/<property_id>` or the standalone numeric property ID.
- The `limit` parameter accepts integers from 1 to 100, defaulting to 20.
- If both `lang` and `locale` are supplied, `lang` takes precedence.
- The `since` parameter filters reviews to those submitted on or after a YYYY-MM-DD date.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/airbnb/reviews.json`](../../../catalog/models/airbnb/reviews.json) · Store page: https://www.sandbase.ai/model/airbnb/reviews
