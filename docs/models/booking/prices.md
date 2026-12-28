# Booking Hotel Room Prices API: pricing, parameters and code examples

`booking/prices` · data API · Booking · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/booking.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=booking%2Fprices#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get room rates, availability, and stay conditions for a specific Booking property across a window of calendar dates.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=booking%2Fprices#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=booking%2Fprices#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "booking/prices", "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('booking/prices', {'url': 'https://www.booking.com/hotel/jp/park-hyatt-tokyo.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("booking/prices", {
  "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"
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
	result, err := c.Run(ctx, "booking/prices", sandbase.Params{
		"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/booking/prices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full URL to a single property page, preferably using the /hotel/ path format. Used by profile to fetch details, reviews to retrieve property reviews, and prices to check room rates. Destination search…  |
| `days` | integer |  | Specifies how many calendar days ahead to query for prices, defaulting to 7 and constrained to 1–30 (values outside this range are clamped). Determines the query date window, not the length of stay for individual room…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `rooms` | integer |  | Specifies the number of rooms for price queries, accepting an integer and defaulting to 1. Determines the requested room count rather than the number of returned room options. Search operates with a fixed count of 1…  |
| `adults` | integer |  | Specifies the adult guest count for price queries, accepting an integer and defaulting to 2. Used as a price query parameter only; does not cap returned room options or initiate a booking. Search operates with a fixed…  |
| `check_in` | string |  | Specifies the check-in date in YYYY-MM-DD format. Search and profile actions require both check_in and check_out to pass stay dates. For prices, this acts as the start date when start_date is omitted. Does not make…  |
| `currency` | string |  | Specifies the currency for property price displays, defaulting to USD. Accepts listed lowercase codes for search and profile actions, and uppercase three-letter codes for prices. This parameter does not change…  |
| `start_date` | string |  | Specifies the start date for daily price lookups in prices using YYYY-MM-DD format. Overrides check_in when both are provided. Does not represent review posting dates or property opening dates.  |

## Details

This endpoint returns room rates, bed arrangements, meal plans, and availability details for a designated hotel. It requires a property URL and accepts optional parameters for guest count, room quantity, start date, calendar query window, and currency.

### Use cases

- Track daily rate fluctuations for specific room types over a multi-day calendar window.
- Compare pricing differences between refundable and non-refundable options for a hotel.
- Verify meal plan inclusions and maximum guest capacities across available rooms.
- Audit available inventory by inspecting remaining room counts for selected dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/booking/prices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full URL to a single property page, preferably using the /hotel/ path format. Used by profile to fetch details, reviews to retrieve property reviews, and prices to check room rates. Destination search URLs are not supported. |
| `adults` | integer | No | Specifies the adult guest count for price queries, accepting an integer and defaulting to 2. Used as a price query parameter only; does not cap returned room options or initiate a booking. Search operates with a fixed count of 2 adults. |
| `check_in` | string | No | Specifies the check-in date in YYYY-MM-DD format. Search and profile actions require both check_in and check_out to pass stay dates. For prices, this acts as the start date when start_date is omitted. Does not make bookings. |
| `currency` | string | No | Specifies the currency for property price displays, defaulting to USD. Accepts listed lowercase codes for search and profile actions, and uppercase three-letter codes for prices. This parameter does not change EveryInfra API billing. |
| `days` | integer | No | Specifies how many calendar days ahead to query for prices, defaulting to 7 and constrained to 1–30 (values outside this range are clamped). Determines the query date window, not the length of stay for individual room rates. |
| `rooms` | integer | No | Specifies the number of rooms for price queries, accepting an integer and defaulting to 1. Determines the requested room count rather than the number of returned room options. Search operates with a fixed count of 1 room. |
| `start_date` | string | No | Specifies the start date for daily price lookups in prices using YYYY-MM-DD format. Overrides check_in when both are provided. Does not represent review posting dates or property opening dates. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "prices",
  "count": 87,
  "platform": "booking",
  "results": [
    {
      "bed_type": "1 king bed",
      "check_in": "2026-12-27",
      "check_out": "2026-12-28",
      "currency": "USD",
      "hotel_name": "Park Hyatt Tokyo",
      "id": "17981012",
      "is_breakfast_included": false,
      "is_refundable": false,
      "max_guests": 2,
      "meal_plan": "Very good breakfast US$47",
      "platform": "booking",
      "price": 1592.64,
      "room_name": "King Room with City View",
      "room_size_sqm": 45,
      "rooms_left": 2,
      "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].hotel_name` | Name of the hotel property. |
| `results[].room_name` | Name and category of the room. |
| `results[].price` | Room rate for the specified stay window in the requested currency. |
| `results[].currency` | Currency code applied to the room rate. |
| `results[].check_in` | Check-in date for the quoted room rate in YYYY-MM-DD format. |
| `results[].check_out` | Check-out date for the quoted room rate in YYYY-MM-DD format. |
| `results[].is_breakfast_included` | Indicates whether breakfast is included in the rate. |
| `results[].is_refundable` | Indicates whether the rate allows for a refundable cancellation. |
| `results[].max_guests` | Maximum number of guests allowed for the room rate. |
| `results[].rooms_left` | Number of remaining rooms available at this rate. |

### Notes

- The url parameter must specify a direct hotel property page, such as a link using the /hotel/ path format.
- Dates must use the YYYY-MM-DD format, and start_date overrides check_in when both are provided.
- The days parameter sets the forward query window between 1 and 30 days, defaulting to 7.
- Fields such as rooms_left, room_view, min_stay, and max_guests may be absent from some result items.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/booking/prices.json`](../../../catalog/models/booking/prices.json) · Store page: https://www.sandbase.ai/model/booking/prices
