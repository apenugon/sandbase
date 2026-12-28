# Eventbrite Events by Date API: pricing, parameters and code examples

`eventbrite/events-by-date` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fevents-by-date#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List Eventbrite events happening within relative timeframes such as today, this weekend, or this month. Filter listings by location slug, category, or keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fevents-by-date#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fevents-by-date#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/events-by-date", "date_range": "this-weekend"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/events-by-date', {'date_range': 'this-weekend'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/events-by-date", {
  "date_range": "this-weekend"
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
	result, err := c.Run(ctx, "eventbrite/events-by-date", sandbase.Params{
		"date_range": "this-weekend",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/events-by-date` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Only events that match these words, 1 to 100 characters; leave it out for all.  |
| `category` | string |  | Only one category, such as music or business; event_categories lists them all. Every category by default.  |
| `location` | string |  | Eventbrite place slug, a city such as tx--austin or a country such as united-kingdom; united-states by default.  |
| `date_range` | string | yes | When the event takes place: today, tomorrow, this-weekend, this-week, next-week or this-month, in the event's local time.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This API returns Eventbrite event listings scheduled for specific periods like today, tomorrow, this weekend, next week, or this month. It accepts a date range alongside optional filters for event category, search keywords, and city or country location slugs. Each entry includes venue addresses, start and end times, organizer identifiers, and ticket links.

### Use cases

- Discover local entertainment and activities scheduled for the upcoming weekend.
- Aggregate upcoming business conferences happening in a specific city next week.
- Monitor live concerts and nightlife taking place on the current date.
- Populate regional tourism directories with upcoming walking tours and museum exhibitions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/events-by-date" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date_range": "this-weekend"}'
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
  "action": "events_by_date",
  "count": 20,
  "next_page_token": "pt1.DzdO4g4KY9UBpFZHNTuhbi5qn_-yyLsK1_865NJKSHTDMd8NLG4sxHmqAMpdHIsnfQQP0rO2rJpt_jzuP4-fOZ5ilxMrUB4HeSVt6lP-QS_f1dX_KHOuOFITvDMJlGQwfCL_vi2QkD_eUB9kZV9bcKBU9...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "eventbrite",
  "results": [
    {
      "address": "2300 East Ocean Boulevard, Long Beach, CA 90803",
      "city": "Long Beach",
      "collected_at": "2026-12-27T18:14:16+00:00",
      "country": "US",
      "end_date": "2026-12-27",
      "end_time": "17:00",
      "id": "2002456476225",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1120678423%2F1376141487213%2F1%2Foriginal.20250911-002201?crop=focalpoint&fit=crop&auto=format%2...",
      "is_cancelled": false,
      "is_online": false,
      "language": "en-us",
      "latitude": 33.7634611,
      "longitude": -118.1648139,
      "organizer_id": "33328965995",
      "platform": "eventbrite",
      "published_at": "2022-10-22T20:49:26+00:00",
      "rank": 1,
      "region": "CA",
      "series_id": "446181690447",
      "start_date": "2026-12-27",
      "start_time": "11:00",
      "summary": "Plan your visit to the Long Beach Museum of Art",
      "tags": [
        "Design"
      ],
      "tickets_url": "https://www.eventbrite.com/checkout-external?eid=2002456476225",
      "timezone": "America/Los_Angeles",
      "title": "Long Beach Museum of Art",
      "url": "https://www.eventbrite.com/e/long-beach-museum-of-art-tickets-2002456476225",
      "venue_name": "Long Beach Museum of Art"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the event. |
| `results[].title` | Full title or headline of the event. |
| `results[].summary` | Short summary describing the event. |
| `results[].start_date` | Calendar date when the event begins, formatted as YYYY-MM-DD. |
| `results[].start_time` | Local time when the event starts, in 24-hour format. |
| `results[].venue_name` | Name of the venue or location hosting the event. |
| `results[].address` | Full street address for the venue. |
| `results[].tickets_url` | Web link to view ticket availability and checkout. |
| `next_page_token` | Token to pass into page_token on the next request to retrieve the following page. |

### Notes

- The date_range parameter requires one of six relative strings: today, tomorrow, this-weekend, this-week, next-week, or this-month.
- The location parameter expects an Eventbrite place slug such as tx--austin or united-kingdom, defaulting to united-states.
- Each page delivers up to 20 results; fetch subsequent records by passing next_page_token as page_token with all other parameters identical.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/events-by-date.json`](../../../catalog/models/eventbrite/events-by-date.json) · Store page: https://www.sandbase.ai/model/eventbrite/events-by-date
