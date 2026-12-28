# Google Maps Place Profile and Review Details API: pricing, parameters and code examples

`google-maps/reviews-profile` · data API · Google Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-maps%2Freviews-profile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive business details, ratings, review summaries, and preview reviews from a Google Maps place URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Freviews-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Freviews-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/reviews-profile", "url": "https://www.google.com/maps/place/?q=place_id:ChIJTfb1d_uHhYARRpn5d_Fk1SU"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-maps/reviews-profile', {'url': 'https://www.google.com/maps/place/?q=place_id:ChIJTfb1d_uHhYARRpn5d_Fk1SU'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-maps/reviews-profile", {
  "url": "https://www.google.com/maps/place/?q=place_id:ChIJTfb1d_uHhYARRpn5d_Fk1SU"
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
	result, err := c.Run(ctx, "google-maps/reviews-profile", sandbase.Params{
		"url": "https://www.google.com/maps/place/?q=place_id:ChIJTfb1d_uHhYARRpn5d_Fk1SU",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-maps/reviews-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A full Google Maps place URL, preferably the URL returned by search with query_place_id preserved. A /place/ URL containing only a name and coordinates may not identify the same business reliably. Use profile for place…  |
| `city` | string |  | A city constraint for place discovery. Although the profile action also exposes this parameter, it cannot move a known business to another city or reliably replace the place URL.  |
| `sort` | string |  | The review order: newest for recent reviews or relevance for the platform's relevance order. Reviews default to newest. On profile, the same name can affect attached review data but does not sort the single place object.  |
| `since` | string |  | The lower publication-date boundary for reviews, preferably in YYYY-MM-DD format. It is not the business opening date. Its presence on the profile action does not mean place details are filtered by opening date.  |
| `language` | string |  | The language used for the query or page content; the default is en. For reviews, lang overrides this value when both are supplied. This setting does not guarantee that every review was written in that language.  |

## Details

This endpoint returns detailed place profile information including business address, operating hours, category, and aggregate ratings. It also provides rating distributions, highlighted topics, and recent preview reviews for the selected location. Supply a full Google Maps place URL with an optional language or sort order preference.

### Use cases

- Display business operating hours and accessibility attributes on a local discovery portal.
- Monitor aggregate rating distributions and review counts for competitor benchmarking.
- Extract common customer review topics and keywords for sentiment analysis.
- Present featured customer reviews alongside business contact details on directory listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-maps/reviews-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.google.com/maps/place/?q=place_id:ChIJTfb1d_uHhYARRpn5d_Fk1SU"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A full Google Maps place URL, preferably the URL returned by search with query_place_id preserved. A /place/ URL containing only a name and coordinates may not identify the same business reliably. Use profile for place details and reviews for that place's reviews. |
| `city` | string | No | A city constraint for place discovery. Although the profile action also exposes this parameter, it cannot move a known business to another city or reliably replace the place URL. |
| `language` | string | No | The language used for the query or page content; the default is en. For reviews, lang overrides this value when both are supplied. This setting does not guarantee that every review was written in that language. |
| `since` | string | No | The lower publication-date boundary for reviews, preferably in YYYY-MM-DD format. It is not the business opening date. Its presence on the profile action does not mean place details are filtered by opening date. |
| `sort` | string | No | The review order: newest for recent reviews or relevance for the platform's relevance order. Reviews default to newest. On profile, the same name can affect attached review data but does not sort the single place object. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "google_maps_reviews",
  "results": {
    "address": "1737 Balboa St, San Francisco, CA 94121",
    "attributes": [
      "Wheelchair accessible entrance"
    ],
    "categories": [
      "Coffee shop"
    ],
    "category": "Coffee shop",
    "city": "San Francisco",
    "collected_at": "2026-12-27T14:51:04+00:00",
    "country_code": "US",
    "feature_id": "0x808587fb77f5f64d:0x25d564f177f99946",
    "image_count": 541,
    "image_url": "https://lh3.googleusercontent.com/grass-cs/AL4_8WjwYA-20MHQL0gLyIhjrxqZv2OYiOqaJFSuPGT0Z3oAlLgUyS-U7DjTL9DTfvh54fOXLoiW5lseJLlvlqnD6dGWXK54LrE0PEZAxKVF0hvFeO...",
    "image_urls": [
      "https://lh3.googleusercontent.com/grass-cs/AL4_8WjwYA-20MHQL0gLyIhjrxqZv2OYiOqaJFSuPGT0Z3oAlLgUyS-U7DjTL9DTfvh54fOXLoiW5lseJLlvlqnD6dGWXK54LrE0PEZAxKVF0hvFeO..."
    ],
    "lat": 37.7764721,
    "lng": -122.47782249999999,
    "name": "The Coffee Movement",
    "neighborhood": "Central Richmond",
    "opening_hours": [
      {
        "day": "Sunday",
        "hours": "7 AM–4 PM"
      }
    ],
    "opening_hours_detail": [
      {
        "date": "2026-12-27",
        "day": "Sunday",
        "hours": [
          "7 AM–4 PM"
        ]
      }
    ],
    "permanently_closed": false,
    "place_id": "ChIJTfb1d_uHhYARRpn5d_Fk1SU",
    "platform": "google_maps_reviews",
    "plus_code": "849VQGGC+HV",
    "postal_code": "94121",
    "rating": 4.8,
    "rating_distribution": {
      "1": 2,
      "2": 1,
      "3": 2,
      "4": 7,
      "5": 88
    },
    "rating_histogram": {
      "1": 14,
      "2": 7,
      "3": 13,
      "4": 45,
      "5": 581
    },
    "rating_scale": 5,
    "review_count": 660,
    "review_highlights": [
      "Yummy iced vanilla spiced latte, friendly service, and cute space!"
    ],
    "review_topics": [
      "espresso"
    ],
    "review_topics_detail": [
      {
        "keyword": "espresso",
        "mention_count": 23
      }
    ],
    "reviews_preview": [
      {
        "id": "Ci9DQUlRQUNvZENodHljRjlvT2pCVU1YTmZTMnRHUkdRNVdqSlhiR3hYWDJGQlVVRRAB",
        "image_urls": [
          "https://lh3.googleusercontent.com/grass-cs/AL4_8Wi1QHbZLnLzOLmfz6Fbb82bXIMGn-Jj_rW3ljMvh2loUhIchCLh8VsGPf4YxnfD3NMCYrncZIdmyaJ56T9NNEnZPIOvH0ncH7885rbQ195cW6..."
        ],
        "language": "en",
        "posted_ago": "5 months ago",
        "posted_at": "2026-07-17T13:39:47+00:00",
        "rating": 5,
        "reviewer_avatar_url": "https://lh3.googleusercontent.com/a-/ALV-UjXoNlBHjoAzWOp_g3BidxOdWfYk9YrrCKgrAz6mjiiO7jizc0mt=s120-c-rp-mo-ba12-br100",
        "reviewer_id": "106162033341168151888",
        "reviewer_name": "Ketsanee Petoudomsiri",
        "reviewer_review_count": 103,
        "reviewer_url": "https://www.google.com/maps/contrib/106162033341168151888",
        "text": "It is a Chic Café and cozy spot in town. The menu is small, but the offerings feel special and unique. The space is a little tiny, yet it is nicely decorated..."
      }
    ],
    "state": "California",
    "temporarily_closed": false,
    "timezone": "America/Los_Angeles",
    "url": "https://www.google.com/maps/place/?q=place_id:ChIJTfb1d_uHhYARRpn5d_Fk1SU",
    "website": "https://www.thecoffeemovement.com/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | The official business or location name. |
| `results.address` | The full physical street address of the location. |
| `results.rating` | The overall average rating score on a 5-point scale. |
| `results.review_count` | The total count of customer reviews recorded for the place. |
| `results.rating_histogram` | The count of reviews broken down across each individual star rating level. |
| `results.opening_hours[]` | The standard schedule of operating hours indexed by weekday. |
| `results.review_topics_detail[].keyword` | A frequently mentioned topic or keyword extracted from user reviews. |
| `results.reviews_preview[].text` | The written content of a preview customer review. |
| `results.reviews_preview[].rating` | The star rating given by the individual reviewer. |

### Notes

- Pass a full Google Maps place URL with a preserved query_place_id for the most accurate business resolution.
- The sort parameter accepts newest or relevance to alter the ordering of attached review previews.
- The since parameter filters reviews using a YYYY-MM-DD boundary without altering base place profile data.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-maps/reviews-profile.json`](../../../catalog/models/google-maps/reviews-profile.json) · Store page: https://www.sandbase.ai/model/google-maps/reviews-profile
