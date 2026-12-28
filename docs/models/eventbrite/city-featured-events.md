# Eventbrite Featured Events in a City API: pricing, parameters and code examples

`eventbrite/city-featured-events` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fcity-featured-events#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List featured events from specific city page sections on Eventbrite, including top, nearby, free, or nightlife listings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fcity-featured-events#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fcity-featured-events#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/city-featured-events", "city": "ma--boston"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/city-featured-events', {'city': 'ma--boston'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/city-featured-events", {
  "city": "ma--boston"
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
	result, err := c.Run(ctx, "eventbrite/city-featured-events", sandbase.Params{
		"city": "ma--boston",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/city-featured-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | Eventbrite city slug such as ny--new-york or united-kingdom--london; popular_cities and nearby_cities return it as location_slug.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `section` | string |  | Which block: top (default), nearby, free or nightlife.  |

## Details

Retrieve curated event blocks showcased on Eventbrite city pages. Provide a city slug and an optional section name to access localized event selections. The response delivers detailed event records including dates, coordinates, tags, and ticket links.

### Use cases

- Display curated local activities on a regional community guide.
- Aggregate free upcoming activities for city-specific event feeds.
- Track top-ranked nightlife venues and gatherings across target markets.
- Incorporate local event recommendations into travel and hospitality apps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/city-featured-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "ma--boston"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | Eventbrite city slug such as ny--new-york or united-kingdom--london; popular_cities and nearby_cities return it as location_slug. |
| `section` | string | No | Which block: top (default), nearby, free or nightlife. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "city_featured_events",
  "count": 8,
  "platform": "eventbrite",
  "results": [
    {
      "address": "TBD, Medford, MA 02155",
      "city": "Medford",
      "collected_at": "2026-12-27T18:14:22+00:00",
      "country": "US",
      "end_date": "2027-01-03",
      "end_time": "15:00",
      "id": "2004781177469",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1197860272%2F871700969353%2F1%2Foriginal.20261112-172440?crop=focalpoint&fit=crop&w=512&auto=for...",
      "is_cancelled": false,
      "is_online": false,
      "language": "en-us",
      "latitude": 42.4274971,
      "longitude": -71.10920120000002,
      "organizer_id": "58309911053",
      "platform": "eventbrite",
      "published_at": "2026-11-12T18:59:11+00:00",
      "rank": 1,
      "region": "MA",
      "start_date": "2027-01-03",
      "start_time": "13:00",
      "summary": "Join us for this FREE hike to meet new friends in the LGBTQIA+ community in the outdoors and start the new year off on a good boot, or foot!",
      "tags": [
        "Hiking"
      ],
      "tickets_url": "https://www.eventbrite.com/checkout-external?eid=2004781177469",
      "timezone": "America/New_York",
      "title": "Queer and Trans Hiking Fell-ows",
      "url": "https://www.eventbrite.com/e/queer-and-trans-hiking-fell-ows-tickets-2004781177469",
      "venue_name": "Please read the bottom of the confirmation email for the location."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of event items returned in the response. |
| `results[].id` | Unique numeric identifier for the event. |
| `results[].title` | Title of the featured event. |
| `results[].start_date` | Starting date of the event in YYYY-MM-DD format. |
| `results[].start_time` | Local starting time of the event. |
| `results[].venue_name` | Name of the venue hosting the event. |
| `results[].address` | Street address where the event takes place. |
| `results[].is_online` | Indicates whether the event takes place virtually instead of at a physical location. |
| `results[].tickets_url` | Direct URL leading to external ticket acquisition. |
| `results[].tags` | Array of category and interest labels assigned to the event. |

### Notes

- The city parameter requires an Eventbrite location slug, such as ma--boston or united-kingdom--london.
- The section parameter filters listings by top, nearby, free, or nightlife blocks, defaulting to top.
- Setting the limit parameter truncates the returned array to the specified count without requesting additional items.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/city-featured-events.json`](../../../catalog/models/eventbrite/city-featured-events.json) · Store page: https://www.sandbase.ai/model/eventbrite/city-featured-events
