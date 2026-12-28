# Eventbrite Events by Organizer API: pricing, parameters and code examples

`eventbrite/organizer-events` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Forganizer-events#inspect)

**Price:** $0.002459 per run in this example (actual price may vary) · **Modes:** sync

List events hosted by an Eventbrite organizer using their profile ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002459 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002459)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Forganizer-events#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Forganizer-events#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/organizer-events", "organizer_id": "3598289939"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/organizer-events', {'organizer_id': '3598289939'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/organizer-events", {
  "organizer_id": "3598289939"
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
	result, err := c.Run(ctx, "eventbrite/organizer-events", sandbase.Params{
		"organizer_id": "3598289939",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/organizer-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `organizer_id` | string | yes | The organizer's numeric ID, the organizer_id on event rows, or an eventbrite.com/o/ link.  |

## Details

This endpoint returns public event listings for a designated Eventbrite organizer. It requires an organizer ID or profile URL and returns details such as start times, ticket availability, and venue names. A limit parameter can be provided to restrict the number of returned items.

### Use cases

- Track upcoming events hosted by a specific organization.
- Monitor ticket availability and sales statuses across an organizer's listings.
- Display an organizer's event schedule on an external calendar or website.
- Collect event page URLs and banner images for directory listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/organizer-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"organizer_id": "3598289939"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `organizer_id` | string | Yes | The organizer's numeric ID, the organizer_id on event rows, or an eventbrite.com/o/ link. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "organizer_events",
  "count": 2,
  "platform": "eventbrite",
  "results": [
    {
      "has_available_tickets": true,
      "id": "1750870423569",
      "image_url": "https://img.evbuc.com/https%3A%2F%2Fcdn.evbuc.com%2Fimages%2F1137416723%2F51775613928%2F1%2Foriginal.20250927-174311?crop=focalpoint&fit=crop&h=230&w=460&aut...",
      "is_cancelled": false,
      "is_free": false,
      "is_online": false,
      "is_sold_out": false,
      "organizer_id": "3598289939",
      "organizer_name": "Art Hearts Fashion",
      "platform": "eventbrite",
      "rank": 1,
      "sales_status": "on_sale",
      "start_date": "2027-02-11",
      "start_time": "19:00:00",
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
| `count` | The total number of event items returned in the response. |
| `results[].id` | The unique numeric identifier for the event. |
| `results[].title` | The name of the event. |
| `results[].start_date` | The date when the event begins in YYYY-MM-DD format. |
| `results[].start_time` | The local time when the event begins in HH:MM:SS format. |
| `results[].timezone` | The local timezone string for the event location. |
| `results[].venue_name` | The name of the physical venue hosting the event. |
| `results[].has_available_tickets` | Indicates whether tickets remain open for registration. |
| `results[].sales_status` | The current ticketing state, such as on_sale. |
| `results[].url` | The public Eventbrite webpage URL for the event. |

### Notes

- The organizer_id parameter accepts a numeric ID, an event row organizer ID, or an eventbrite.com/o/ profile URL.
- The response returns up to 50 events per request.
- Setting the limit parameter trims the returned list to the specified maximum number of events.
- Event end times and specific ticket cost amounts are not included in this response.

### Pricing

$0.002459 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/organizer-events.json`](../../../catalog/models/eventbrite/organizer-events.json) · Store page: https://www.sandbase.ai/model/eventbrite/organizer-events
