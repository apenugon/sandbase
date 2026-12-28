# Expedia Hotel Reviews API: pricing, parameters and code examples

`expedia/reviews` · data API · Expedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/expedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=expedia%2Freviews#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List guest reviews, ratings, and stay details for a specific property using an Expedia or Hotels.com hotel URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "expedia/reviews", "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('expedia/reviews', {'url': 'https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("expedia/reviews", {
  "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"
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
	result, err := c.Run(ctx, "expedia/reviews", sandbase.Params{
		"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/expedia/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Accepts a single hotel page URL from Expedia or compatible Hotels.com links to fetch property profiles or reviews. It does not accept search result pages. Car rental queries must pass full search URLs via the keyword…  |
| `sort` | string |  | Review order for reviews: newest, relevance, top_rated, or most_helpful.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `since` | string |  | Sets the lower date bound for hotel review queries using YYYY-MM-DD format, taking precedence over reviews_from. It does not filter hotel opening dates or car rental pickup periods.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `reviews_from` | string |  | Acts as a compatibility input for the review start date, accepting YYYY-MM-DD. When since is provided simultaneously, since takes precedence. It does not filter hotel stay dates.  |

## Details

This endpoint returns customer feedback, ratings, stay durations, and trip types for a specified lodging property. It requires a direct Expedia or compatible Hotels.com hotel page URL. Optional parameters allow sorting by recency or relevance, filtering by date, and paginating through historical records.

### Use cases

- Analyze guest satisfaction and recurring feedback trends across specific hotel locations.
- Track recent service quality changes by filtering reviews with a lower date threshold.
- Compare traveler demographics and trip purposes across competing accommodations.
- Aggregate guest scores and amenity ratings into hospitality monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/expedia/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Accepts a single hotel page URL from Expedia or compatible Hotels.com links to fetch property profiles or reviews. It does not accept search result pages. Car rental queries must pass full search URLs via the keyword parameter instead. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `reviews_from` | string | No | Acts as a compatibility input for the review start date, accepting YYYY-MM-DD. When since is provided simultaneously, since takes precedence. It does not filter hotel stay dates. |
| `since` | string | No | Sets the lower date bound for hotel review queries using YYYY-MM-DD format, taking precedence over reviews_from. It does not filter hotel opening dates or car rental pickup periods. |
| `sort` | string | No | Review order for reviews: newest, relevance, top_rated, or most_helpful. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.xkr3ObILj4h8-8ukVa4anvTsdwbC8g-UxanDb5u2FgY7Q0W42APVSihfQkmaKhZ0ZHn1HXfBTTIhvxNYY7IS0f_uWB_x1oF5HbkMLssyaur-2edDamPI14AoexPEtTzcnBVGOIMrJGIP7evh5xMvOVXfG...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "expedia",
  "results": [
    {
      "author_name": "HiROSHI",
      "hotel_id": "969939",
      "hotel_name": "Park Hyatt Tokyo",
      "hotel_rating": 9.6,
      "hotel_url": "https://www.expedia.com/h969939.Hotel-Information",
      "id": "6b14aa787742b1712e69fc5d",
      "platform": "expedia",
      "posted_at": "2026-12-26T00:00:00+00:00",
      "rating": 10,
      "rating_label": "Excellent",
      "rating_scale": 10,
      "stay_date": "2026-12-01T00:00:00+00:00",
      "stay_duration": 1,
      "text": "",
      "title": "",
      "trip_type": "Stayed 1 night in Dec 2026",
      "verified": true
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token string used to fetch the subsequent page of reviews. |
| `results[].author_name` | Display name of the user who submitted the review. |
| `results[].hotel_id` | Unique numerical identifier of the hotel on the platform. |
| `results[].hotel_name` | Name of the hotel property associated with the review. |
| `results[].rating` | Numerical score awarded by the reviewer. |
| `results[].rating_label` | Descriptive rating grade assigned to the numerical score, such as Excellent or Good. |
| `results[].stay_date` | Timestamp indicating when the guest stay occurred. |
| `results[].stay_duration` | Total count of nights the guest spent at the property. |
| `results[].text` | Written commentary provided by the reviewer. |
| `results[].liked[]` | List of specific aspects or amenities the reviewer singled out favorably. |

### Notes

- Supply a direct hotel detail URL; search result pages are rejected.
- Pagination relies on passing the previous response's next_page_token into page_token, valid for 24 hours.
- The since parameter expects YYYY-MM-DD format and overrides reviews_from if both are supplied.
- Language tags are not guaranteed and may be omitted from certain review entries.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/expedia/reviews.json`](../../../catalog/models/expedia/reviews.json) · Store page: https://www.sandbase.ai/model/expedia/reviews
