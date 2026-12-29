# Ground Travel Train and Bus Search API: pricing, parameters and code examples

`ground-travel/search` · data API · Ground Travel · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ground-travel.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ground-travel%2Fsearch#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

Search train and bus connections between European cities for a designated departure date. Returns scheduled operators, station locations, departure and arrival times, transfers, and total fares.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ground-travel%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ground-travel%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ground-travel/search", "origin": "Berlin", "destination": "Prague", "date": "2027-01-26"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ground-travel/search', {'origin': 'Berlin', 'destination': 'Prague', 'date': '2027-01-26'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ground-travel/search", {
  "origin": "Berlin",
  "destination": "Prague",
  "date": "2027-01-26"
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
	result, err := c.Run(ctx, "ground-travel/search", sandbase.Params{
		"origin": "Berlin",
		"destination": "Prague",
		"date": "2027-01-26",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ground-travel/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Departure date in YYYY-MM-DD format (e.g. 2027-01-26), from today up to 364 days ahead.  |
| `mode` | string |  | Which trips to return: train, bus or both (default both). one of: `train`, `bus`, `both`; default `"both"` |
| `sort` | string |  | Order of the trips: departure (earliest first, the default), arrival, price (cheapest first) or duration (shortest first). one of: `departure`, `arrival`, `price`, `duration`; default `"departure"` |
| `limit` | integer |  | Trips per page (1-100, default 100). A search has at most 50 pages, so on a busy route a very small limit does not reach every trip. default `100`; range 1–100 |
| `adults` | integer |  | Number of adults (1-9, default 1). Prices are for the whole party. At most 9 travelers in total. default `1`; range 1–9 |
| `cursor` | string |  | The nextCursor of the previous page, to get the next one. Omit it for the first page.  |
| `origin` | string | yes | Departure city by name (e.g. Berlin). Add the country when the name is common (e.g. Valencia, Spain).  |
| `children` | integer |  | Number of children aged 6 to 11 (e.g. 1). range 0–8 |
| `currency` | string |  | Currency of the prices (default EUR). one of: `EUR`, `USD`, `GBP`, `CHF`, `PLN`, `CZK`, `SEK`, `NOK`, `DKK`, `HUF`, `RON`; default `"EUR"` |
| `destination` | string | yes | Arrival city by name (e.g. Prague).  |

## Details

This endpoint returns scheduled train and bus connections between two European cities on a chosen calendar date. Each trip entry details departure and arrival stations, local timings, transit duration, intermediate legs, and total fares for all passengers. Requests require an origin city, a destination city, and a departure date.

### Use cases

- Compare schedules and journey durations across multiple rail and bus operators on a European transit corridor.
- Display available one-way intercity connections between European destinations inside a travel planning interface.
- Order transit choices by departure time, arrival time, total duration, or overall fare.
- Inspect multi-segment journeys by reviewing individual route legs, line numbers, and operating carriers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ground-travel/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2027-01-26", "origin": "Berlin", "destination": "Prague"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `origin` | string | Yes | Departure city by name (e.g. Berlin). Add the country when the name is common (e.g. Valencia, Spain). |
| `destination` | string | Yes | Arrival city by name (e.g. Prague). |
| `date` | string | Yes | Departure date in YYYY-MM-DD format (e.g. 2027-01-26), from today up to 364 days ahead. |
| `mode` | string | No | Which trips to return: train, bus or both (default both). |
| `sort` | string | No | Order of the trips: departure (earliest first, the default), arrival, price (cheapest first) or duration (shortest first). |
| `limit` | integer | No | Trips per page (1-100, default 100). A search has at most 50 pages, so on a busy route a very small limit does not reach every trip. |
| `adults` | integer | No | Number of adults (1-9, default 1). Prices are for the whole party. At most 9 travelers in total. |
| `cursor` | string | No | The nextCursor of the previous page, to get the next one. Omit it for the first page. |
| `children` | integer | No | Number of children aged 6 to 11 (e.g. 1). |
| `currency` | string | No | Currency of the prices (default EUR). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": null,
    "trips": [
      {
        "arrivalCountry": "CZ",
        "arrivalDate": "2027-01-26",
        "arrivalStation": "Praha, ÚAN Florenc",
        "arrivalTime": "04:40",
        "changes": 0,
        "currency": "EUR",
        "departureCountry": "DE",
        "departureDate": "2027-01-26",
        "departureStation": "Berlin, Bahnhof Südkreuz",
        "departureTime": "00:15",
        "durationMinutes": 265,
        "legs": [
          {
            "arrivalDate": "2027-01-26",
            "arrivalTime": "04:40",
            "departureDate": "2027-01-26",
            "departureTime": "00:15",
            "durationMinutes": 265,
            "lineNumber": "FlixBus",
            "mode": "bus",
            "operator": "FlixBus"
          }
        ],
        "mode": "bus",
        "operator": "FlixBus",
        "price": 20.58,
        "ticketsLeft": null
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.nextCursor` | Token used to retrieve the subsequent page of results, or null if no further results exist. |
| `data.trips[].departureStation` | Name of the departure station or bus stop. |
| `data.trips[].arrivalStation` | Name of the arrival station or bus stop. |
| `data.trips[].departureTime` | Local departure time in 24-hour HH:MM format. |
| `data.trips[].durationMinutes` | Total travel duration in minutes from departure to arrival, including transfers. |
| `data.trips[].changes` | Number of vehicle transfers required between origin and destination. |
| `data.trips[].legs[].operator` | Name of the carrier operating that specific travel segment. |
| `data.trips[].price` | Total ticket fare for the requested number of adult and child passengers. |

### Notes

- Dates must follow YYYY-MM-DD format and cannot exceed 364 days into the future.
- City names serve as input for origin and destination without requiring specific station codes.
- Pagination utilizes cursor tokens with a maximum of 100 trips per page across up to 50 pages.
- Rail schedules in Germany, Great Britain, Sweden, Denmark, and Poland provide partial daily coverage centered on morning departures.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ground-travel/search.json`](../../../catalog/models/ground-travel/search.json) · Store page: https://www.sandbase.ai/model/ground-travel/search
