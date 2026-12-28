# Eventbrite Free Events by Date API: pricing, parameters and code examples

`eventbrite/free-events-by-date` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Ffree-events-by-date#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List free Eventbrite events filtered by date range, location, category, or keyword. Returns venue addresses, geographic coordinates, start times, and direct ticket links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ffree-events-by-date#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ffree-events-by-date#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/free-events-by-date", "date_range": "this-month"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/free-events-by-date', {'date_range': 'this-month'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/free-events-by-date", {
  "date_range": "this-month"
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
	result, err := c.Run(ctx, "eventbrite/free-events-by-date", sandbase.Params{
		"date_range": "this-month",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/free-events-by-date` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Only events that match these words, 1 to 100 characters; leave it out for all.  |
| `category` | string |  | Only one category, such as music or business; event_categories lists them all. Every category by default.  |
| `location` | string |  | Eventbrite place slug, a city such as tx--austin or a country such as united-kingdom; united-states by default.  |
| `date_range` | string | yes | When the event takes place: today, tomorrow, this-weekend, this-week, next-week or this-month, in the event's local time.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

Retrieve free Eventbrite events scheduled within a designated time window and geographic area. Supply a date range such as today, tomorrow, or this-month, alongside optional location, keyword, and category filters. Responses provide batches of 20 events complete with venue information and direct links.

### Use cases

- Display upcoming free local community gatherings inside a city guide application.
- Track recurring fitness meetups and open club runs across metropolitan areas.
- Aggregate no-cost weekend entertainment choices for regional tourism calendars.
- Notify neighborhood groups about upcoming seasonal holiday celebrations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/free-events-by-date" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date_range": "this-month"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date_range` | string | Yes | When the event takes place: today, tomorrow, this-weekend, this-week, next-week or this-month, in the event's local time. |
| `category` | string | No | Only one category, such as music or business; event_categories lists them all. Every category by default. |
| `keyword` | string | No | Only events that match these words, 1 to 100 characters; leave it out for all. |
| `location` | string | No | Eventbrite place slug, a city such as tx--austin or a country such as united-kingdom; united-states by default. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "free_events_by_date",
  "count": 20,
  "next_page_token": "pt1.xq6GEajP9G3GnddBAMFvw_vpI7KWSgUADbA8hhphswmRkIKHsnOI_dkzwkhmix2CX8uqCrpbmHKr0YM8-i8aQooNJ3zyO_eHwKuWiEUJgCXzMpCj4g9CRBm4Idok1LG9N2Bo61QxnlgL8xoEk4vjOAO8V...",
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
      "collected_at": "2026-12-27T18:14:17+00:00",
      "country": "US",
      "end_date": "2026-12-27",
      "end_time": "21:00",
      "id": "313979339657",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1197697848%2F213642457492%2F1%2Foriginal.20261110-171821?crop=focalpoint&fit=crop&auto=format%2C...",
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
| `results[].id` | Unique Eventbrite event identifier. |
| `results[].title` | Name of the event. |
| `results[].start_date` | Local calendar date when the event begins in YYYY-MM-DD format. |
| `results[].start_time` | Local start time in 24-hour HH:MM format. |
| `results[].venue_name` | Name of the physical venue or host facility. |
| `results[].address` | Full street address of the event location. |
| `results[].latitude` | Geographic latitude coordinate of the venue. |
| `results[].longitude` | Geographic longitude coordinate of the venue. |
| `results[].tickets_url` | Direct URL to reserve tickets on Eventbrite. |
| `next_page_token` | Token to pass as page_token in the next request to fetch subsequent results. |

### Notes

- Valid date_range inputs are today, tomorrow, this-weekend, this-week, next-week, and this-month, calculated in the event's local time.
- The default location is united-states unless specified using a country or city slug such as tx--austin.
- Pagination delivers up to 20 results per call; pass next_page_token into page_token while keeping other parameters unchanged.
- When reaching the final page of results, next_page_token is omitted from the response.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/free-events-by-date.json`](../../../catalog/models/eventbrite/free-events-by-date.json) · Store page: https://www.sandbase.ai/model/eventbrite/free-events-by-date
