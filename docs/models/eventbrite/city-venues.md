# Eventbrite City Venues API: pricing, parameters and code examples

`eventbrite/city-venues` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fcity-venues#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List venues hosting events in a specified city, including addresses, geographic coordinates, and associated event listings.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=20 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(20.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fcity-venues#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fcity-venues#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/city-venues", "city": "ny--new-york"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/city-venues', {'city': 'ny--new-york'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/city-venues", {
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
	result, err := c.Run(ctx, "eventbrite/city-venues", sandbase.Params{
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

Same call via the path form: `POST /v1/api/eventbrite/city-venues` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | Eventbrite's own name for the city, such as ny--new-york; popular_cities and nearby_cities return it as location_slug.  |
| `page` | integer |  | Page number, 1 to 49; the default is 1. Each page covers 20 events and is one call.  |
| `limit` | integer |  | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. default `20`; range 1–20 |
| `category` | string |  | Keep the venues of one kind of event, such as music, business or food-and-drink; omit it for all.  |

## Details

This endpoint returns venue records derived from events listed on a city page. It requires a city location slug, with optional parameters to filter by event category and browse through numbered pages.

### Use cases

- Plotting active event locations on a city map using latitude and longitude coordinates.
- Identifying popular venues hosting gatherings in specific categories like music or food and drink.
- Building a local directory of clubs, halls, and meeting spaces with verified street addresses.
- Tracking which venues host multiple gatherings on current city event listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/city-venues" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "ny--new-york"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | Eventbrite's own name for the city, such as ny--new-york; popular_cities and nearby_cities return it as location_slug. |
| `category` | string | No | Keep the venues of one kind of event, such as music, business or food-and-drink; omit it for all. |
| `page` | integer | No | Page number, 1 to 49; the default is 1. Each page covers 20 events and is one call. |
| `limit` | integer | No | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "city_venues",
  "count": 49,
  "platform": "eventbrite",
  "results": [
    {
      "address": "180 Orchard Street #14th floor, New York, NY 10002",
      "city": "New York",
      "country": "US",
      "event_count": 5,
      "event_ids": [
        "2005090679197"
      ],
      "event_titles": [
        "This is 30ish [90s-10s]"
      ],
      "latitude": 40.7219297,
      "longitude": -73.9881633,
      "platform": "eventbrite",
      "rank": 1,
      "region": "NY",
      "venue_name": "The Club by Mr. Purple"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of venue entries returned for the request. |
| `results[].venue_name` | Name of the venue hosting the events. |
| `results[].address` | Full street address of the venue, including city, state, and postal code. |
| `results[].latitude` | Geographic latitude coordinate of the venue. |
| `results[].longitude` | Geographic longitude coordinate of the venue. |
| `results[].rank` | Order rank of the venue on the current page. |
| `results[].event_count` | Number of events hosted at this venue on the requested page. |
| `results[].event_ids[]` | List of event IDs taking place at this venue on the current page. |
| `results[].event_titles[]` | Titles of the events taking place at this venue on the current page. |

### Notes

- The city parameter accepts Eventbrite location slugs such as 'ny--new-york'.
- Pagination accepts page numbers from 1 to 49, where each page processes 20 events.
- The event_count, event_ids, and event_titles arrays reflect events present on the retrieved page only.
- The limit parameter controls row counts between 1 and 20, defaulting to 20.

### Pricing

$0.045 per block of 20 rows: the default 20 rows cost $0.045, up to 20 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/city-venues.json`](../../../catalog/models/eventbrite/city-venues.json) · Store page: https://www.sandbase.ai/model/eventbrite/city-venues
