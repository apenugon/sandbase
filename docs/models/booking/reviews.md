# Booking Hotel Reviews API: pricing, parameters and code examples

`booking/reviews` · data API · Booking · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/booking.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=booking%2Freviews#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List guest reviews, scores, and stay details for a specific Booking.com property using its hotel page URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=booking%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=booking%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "booking/reviews", "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('booking/reviews', {'url': 'https://www.booking.com/hotel/jp/park-hyatt-tokyo.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("booking/reviews", {
  "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"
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
	result, err := c.Run(ctx, "booking/reviews", sandbase.Params{
		"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/booking/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full URL to a single property page, preferably using the /hotel/ path format. Used by profile to fetch details, reviews to retrieve property reviews, and prices to check room rates. Destination search…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns visitor ratings, feedback text, room types, and traveler demographics from a single Booking.com accommodation. It requires a direct property page URL, with optional parameters to adjust response size and navigate through subsequent pages.

### Use cases

- Track guest satisfaction and review sentiment trends for specific hotels over time.
- Benchmark room-level feedback and overall ratings against competing local properties.
- Extract guest-uploaded photos and comments across different room categories.
- Analyze traveler profiles, trip lengths, and origin countries across accommodations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/booking/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full URL to a single property page, preferably using the /hotel/ path format. Used by profile to fetch details, reviews to retrieve property reviews, and prices to check room rates. Destination search URLs are not supported. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.FRv1mB9VaIY-Q2kIesRUOdueE_P7dWxZdHF6CCYUleD-3my_YzI6t35YJlSdtYc4RGJw2VZEJn9S6Cfi6muLjopj0ahlv4cNN3gK187AzzFYRG5lvce4QSmrjWZlyBByhXgtgSe5xOgINEC8kwiCm0YaX...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "booking",
  "results": [
    {
      "author_country": "United Kingdom",
      "author_country_code": "GB",
      "author_name": "Julian",
      "collected_at": "2026-12-27T14:48:02+00:00",
      "hotel_id": "179810",
      "id": "e9f09c2feeb5bf99",
      "language": "en",
      "nights": 3,
      "platform": "booking",
      "posted_at": "2026-12-10T10:31:14+00:00",
      "rating": 9,
      "rating_scale": 10,
      "room_id": "17981013",
      "room_name": "Deluxe King Room",
      "stay_date": "2026-12-06T00:00:00.000Z",
      "title": "Superb hotel with wonderful views. As one would expect from the brand and for the price.",
      "traveler_type": "couples"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].author_name` | Display name of the guest who submitted the review. |
| `results[].author_country` | Country of residence associated with the review author. |
| `results[].rating` | Numerical score assigned to the property by the reviewer. |
| `results[].rating_scale` | Maximum possible score for the property review score scale. |
| `results[].room_name` | Name of the specific room category booked for the stay. |
| `results[].nights` | Number of nights the guest stayed at the accommodation. |
| `results[].traveler_type` | Traveler category tag such as couples or solo travellers. |
| `results[].image_urls[]` | Direct link to an image uploaded with the review. |
| `next_page_token` | Pagination token required to retrieve the subsequent batch of reviews. |

### Notes

- The url parameter must point to a specific property page, typically containing the /hotel/ path; destination search URLs are not supported.
- Pagination uses next_page_token, which remains valid for 24 hours and is absent on the final page.
- The limit parameter accepts integer values from 1 to 100, with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/booking/reviews.json`](../../../catalog/models/booking/reviews.json) · Store page: https://www.sandbase.ai/model/booking/reviews
