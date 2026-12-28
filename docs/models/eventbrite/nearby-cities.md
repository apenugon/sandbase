# Eventbrite Nearby Cities API: pricing, parameters and code examples

`eventbrite/nearby-cities` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Fnearby-cities#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List neighboring cities with active Eventbrite events based on a specified city location slug.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=30 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(30.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fnearby-cities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Fnearby-cities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/nearby-cities", "city": "ny--new-york"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/nearby-cities', {'city': 'ny--new-york'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/nearby-cities", {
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
	result, err := c.Run(ctx, "eventbrite/nearby-cities", sandbase.Params{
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

Same call via the path form: `POST /v1/api/eventbrite/nearby-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | Eventbrite's own name for the city, such as ny--new-york; popular_cities and nearby_cities return it as location_slug.  |
| `limit` | integer |  | Rows to return, 1 to 30 (default 30). Billed per block of 30 rows. default `30`; range 1–30 |

## Details

This endpoint returns up to 30 nearby cities with events on Eventbrite, ordered by proximity to the target area. Requests require an Eventbrite city identifier such as ny--new-york, with an optional limit parameter. Each result includes the city name, location slug, proximity rank, distance, and directory link.

### Use cases

- Expand local event discovery across regional borders and neighboring suburbs.
- Populate location-based navigation menus for regional event search portals.
- Aggregate event listings around metropolitan hubs for travel guides.
- Identify neighboring markets within driving distance for event attendees.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/nearby-cities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "ny--new-york"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | Eventbrite's own name for the city, such as ny--new-york; popular_cities and nearby_cities return it as location_slug. |
| `limit` | integer | No | Rows to return, 1 to 30 (default 30). Billed per block of 30 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "nearby_cities",
  "count": 30,
  "platform": "eventbrite",
  "results": [
    {
      "city": "ny--new-york",
      "distance_text": "5 miles away",
      "id": "85975295",
      "location_slug": "nj--jersey-city",
      "name": "Jersey City",
      "platform": "eventbrite",
      "rank": 1,
      "url": "https://www.eventbrite.com/ttd/nj--jersey-city/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of nearby cities returned in the response. |
| `results[]` | Array of nearby cities hosting events on Eventbrite. |
| `results[].id` | The Eventbrite location identifier for the nearby city. |
| `results[].name` | The display name of the nearby city. |
| `results[].location_slug` | The slug identifier for the nearby city used in subsequent location queries. |
| `results[].distance_text` | Human-readable distance from the queried city. |
| `results[].rank` | Proximity rank relative to the queried city, starting at 1 for the nearest. |
| `results[].url` | Direct URL to the things-to-do page for the nearby city on Eventbrite. |

### Notes

- The city parameter requires an Eventbrite location slug formatted with state or region prefixes, such as ny--new-york.
- The limit parameter accepts integers between 1 and 30, with a default value of 30.
- Results return sorted by proximity, placing the nearest cities first.

### Pricing

$0.0045 per block of 30 rows: the default 30 rows cost $0.0045, up to 30 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/nearby-cities.json`](../../../catalog/models/eventbrite/nearby-cities.json) · Store page: https://www.sandbase.ai/model/eventbrite/nearby-cities
