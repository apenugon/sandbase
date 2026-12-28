# Eventbrite Free Events API: pricing, parameters and code examples

`eventbrite/free-events` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Ffree-events#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List free events on Eventbrite by location, category, and keyword. Returns event schedules, venue names, street addresses, and ticket links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ffree-events#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ffree-events#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/free-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/free-events', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/free-events", {});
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
	result, err := c.Run(ctx, "eventbrite/free-events", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/free-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Only events that match these words, 1 to 100 characters; leave it out for all.  |
| `category` | string |  | Only one category, such as music or business; event_categories lists them all. Every category by default.  |
| `location` | string |  | Eventbrite place slug, a city such as tx--austin or a country such as united-kingdom; united-states by default.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns free event listings from Eventbrite, including dates, times, coordinates, and venue details. Filter events using an Eventbrite location slug, an optional single category, or search terms. Results paginate at 20 items per response using a page token.

### Use cases

- Populating community calendars with zero-cost local activities.
- Tracking free music and social gatherings within a specific city.
- Mapping upcoming no-cost events across a metropolitan area using latitude and longitude coordinates.
- Aggregating no-admission workshops and networking sessions for student directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/free-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only one category, such as music or business; event_categories lists them all. Every category by default. |
| `keyword` | string | No | Only events that match these words, 1 to 100 characters; leave it out for all. |
| `location` | string | No | Eventbrite place slug, a city such as tx--austin or a country such as united-kingdom; united-states by default. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "free_events",
  "count": 20,
  "next_page_token": "pt1.zdlB3xEXuTA96wAsr0yLCV5hmaSfoytIYpQ57Eidr6h5NbfRGMJL5ylnf0LM03BdmdN7V7QDWgd3OUOFmj9Do37EzEOycHXfzEG6MtR9Lhe88rSJXhsf3n25PeO4iDzP8UFo4St7vZ84iS1tAB67J1jkq...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "eventbrite",
  "results": [
    {
      "address": "2520 Piedmont Rd NE, Atlanta, GA 30324",
      "city": "Atlanta",
      "collected_at": "2026-12-27T18:14:14+00:00",
      "country": "US",
      "end_date": "2026-12-27",
      "end_time": "21:00",
      "id": "313979339657",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1197697848%2F213642457492%2F1%2Foriginal.20261110-171821?crop=focalpoint&fit=crop&w=512&auto=for...",
      "is_cancelled": false,
      "is_online": false,
      "language": "en-us",
      "latitude": 33.8239046,
      "longitude": -84.3676974,
      "organizer_id": "13918197129",
      "platform": "eventbrite",
      "published_at": "2022-04-05T00:32:47+00:00",
      "rank": 1,
      "region": "GA",
      "start_date": "2026-12-27",
      "start_time": "17:00",
      "summary": "EVERY SUNDAY",
      "tags": [
        "Hip Hop / Rap"
      ],
      "tickets_url": "https://www.eventbrite.com/checkout-external?eid=313979339657",
      "timezone": "America/New_York",
      "title": "ROOFTOP VYBEZ SUNDAY FUNDAY | EVERY SUNDAY",
      "url": "https://www.eventbrite.com/e/rooftop-vybez-sunday-funday-every-sunday-tickets-313979339657",
      "venue_name": "Visions Resturant & Lounge"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the event. |
| `results[].title` | Name of the event. |
| `results[].start_date` | Date when the event starts in YYYY-MM-DD format. |
| `results[].start_time` | Time when the event starts in local 24-hour format. |
| `results[].venue_name` | Name of the venue hosting the event. |
| `results[].address` | Street address of the venue. |
| `results[].latitude` | Geographic latitude coordinate of the venue. |
| `results[].longitude` | Geographic longitude coordinate of the venue. |
| `results[].tickets_url` | Direct link to the ticket checkout page. |
| `next_page_token` | Pagination token to pass as page_token to retrieve the subsequent page of results. |

### Notes

- The location parameter accepts Eventbrite place slugs such as tx--austin or united-kingdom, defaulting to united-states.
- Each call returns up to 20 results; pass next_page_token as page_token in the next request to advance pagination.
- The final page of results omits the next_page_token field.
- Keyword filters accept strings between 1 and 100 characters.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/free-events.json`](../../../catalog/models/eventbrite/free-events.json) · Store page: https://www.sandbase.ai/model/eventbrite/free-events
