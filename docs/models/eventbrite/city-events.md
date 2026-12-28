# Eventbrite City Events API: pricing, parameters and code examples

`eventbrite/city-events` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fcity-events#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List public events in an Eventbrite city by location slug, with optional filtering by category and search keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fcity-events#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fcity-events#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/city-events", "city": "ny--new-york"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/city-events', {'city': 'ny--new-york'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/city-events", {
  "city": "ny--new-york"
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
	result, err := c.Run(ctx, "eventbrite/city-events", sandbase.Params{
		"city": "ny--new-york",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/city-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | Eventbrite city slug such as ny--new-york or united-kingdom--london; popular_cities and nearby_cities return it as location_slug.  |
| `keyword` | string |  | Only events that match these words, 1 to 100 characters; leave it out for all.  |
| `category` | string |  | Only one category, such as music or business; event_categories lists them all. Every category by default.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns public events hosted within a chosen city, including event dates, venue names, street addresses, coordinates, and classification tags. A city slug is required for every request. Results return in pages of 20 items and can be filtered by category or keyword.

### Use cases

- Aggregate upcoming local gatherings and conferences into a regional directory.
- Plot weekend events on an interactive metropolitan map using venue coordinates.
- Monitor upcoming social gatherings and nightlife options matching specific keywords.
- Filter local entertainment options by category to display relevant community listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/city-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "ny--new-york"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | Eventbrite city slug such as ny--new-york or united-kingdom--london; popular_cities and nearby_cities return it as location_slug. |
| `category` | string | No | Only one category, such as music or business; event_categories lists them all. Every category by default. |
| `keyword` | string | No | Only events that match these words, 1 to 100 characters; leave it out for all. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "city_events",
  "count": 20,
  "next_page_token": "pt1.P0RHArtpoC0O4ojXwFBJpElLP9ArHAQk2xS6kHupljBF5eh6RjCfaqYCmVkQgLkn6emsU0rjhswKMaDuNzJv252IDdnen-cWOIFvJcKW6eQA_zc2ypml_zY26r1H-fenzmje2okdc00sajX4RHqYHgAFJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "eventbrite",
  "results": [
    {
      "address": "172 Norfolk St., New York City, NY 10002",
      "city": "New York City",
      "collected_at": "2026-12-27T18:14:11+00:00",
      "country": "US",
      "end_date": "2027-02-14",
      "end_time": "21:00",
      "id": "1750870423569",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1137416723%2F51775613928%2F1%2Foriginal.20250927-174311?crop=focalpoint&fit=crop&h=200&auto=form...",
      "is_cancelled": false,
      "is_online": false,
      "language": "en-us",
      "latitude": 40.7211655,
      "longitude": -73.9857196,
      "organizer_id": "3598289939",
      "platform": "eventbrite",
      "published_at": "2025-09-27T17:50:03+00:00",
      "rank": 1,
      "region": "NY",
      "start_date": "2027-02-11",
      "start_time": "19:00",
      "summary": "New York Fashion Week Powered by Art Hearts Fashion",
      "tags": [
        "Fashion"
      ],
      "tickets_url": "https://www.eventbrite.com/checkout-external?eid=1750870423569",
      "timezone": "America/New_York",
      "title": "New York Fashion Week FEB 2027",
      "url": "https://www.eventbrite.com/e/new-york-fashion-week-feb-2027-tickets-1750870423569",
      "venue_name": "Angel Orensanz"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the event on Eventbrite. |
| `results[].title` | Title of the event. |
| `results[].start_date` | Starting date of the event in YYYY-MM-DD format. |
| `results[].venue_name` | Name of the venue or facility hosting the event. |
| `results[].address` | Full street address of the venue. |
| `results[].latitude` | Geographic latitude of the venue location. |
| `results[].tags` | List of descriptive topic tags and format labels assigned to the event. |
| `results[].tickets_url` | Direct URL to access ticketing for the event. |
| `next_page_token` | Pagination token to provide in the next request to retrieve the next page of results. |

### Notes

- The city parameter requires an Eventbrite location slug, such as 'ny--new-york' or 'united-kingdom--london'.
- Each page returns up to 20 events.
- To retrieve the next page, pass next_page_token into page_token while keeping all other query parameters unchanged.
- When no further results are available, next_page_token is omitted.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/city-events.json`](../../../catalog/models/eventbrite/city-events.json) · Store page: https://www.sandbase.ai/model/eventbrite/city-events
