# Airbnb Listing Availability Calendar API: pricing, parameters and code examples

`airbnb/calendar` · data API · Airbnb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/airbnb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=airbnb%2Fcalendar#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get daily booking availability and stay restrictions for an Airbnb listing using its URL or property ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Fcalendar#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=airbnb%2Fcalendar#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "airbnb/calendar", "url": "https://www.airbnb.com/rooms/12937"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('airbnb/calendar', {'url': 'https://www.airbnb.com/rooms/12937'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("airbnb/calendar", {
  "url": "https://www.airbnb.com/rooms/12937"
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
	result, err := c.Run(ctx, "airbnb/calendar", sandbase.Params{
		"url": "https://www.airbnb.com/rooms/12937",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/airbnb/calendar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `since` | string |  | Sets a YYYY-MM-DD start date with action-dependent scope: for reviews, it sets the starting review date; for calendar, it sets the date window start and overrides start_date and check_in.  |
| `until` | string |  | Sets the YYYY-MM-DD end date for the calendar action and overrides end_date and check_out. This parameter controls calendar date windows and does not filter review publication dates.  |
| `check_in` | string |  | Sets a compatibility YYYY-MM-DD start date for the calendar action. If start_date is also supplied, start_date takes precedence; providing since overrides both. Querying calendar dates does not initiate a booking.  |
| `end_date` | string |  | Sets the YYYY-MM-DD end date for calendar availability queries. If omitted, the request falls back to check_out or 30 days from the query date (not start_date plus 30 days). Providing until overrides this parameter.  |
| `check_out` | string |  | Sets a compatibility YYYY-MM-DD end date for the calendar action. If end_date is also supplied, end_date takes precedence; providing until overrides both. Querying calendar dates does not hold property availability.  |
| `start_date` | string |  | Sets the YYYY-MM-DD start date for calendar availability queries. If omitted, the request falls back to check_in or the current date. Providing since overrides this parameter.  |

## Details

This endpoint returns day-by-day reservation availability, check-in eligibility, and stay length requirements for an Airbnb property. It requires a listing URL or room ID and accepts optional date boundaries to set the inspection window. If no dates are specified, the calendar defaults to a 30-day range starting from the current date.

### Use cases

- Track open and blocked booking dates for individual properties over time.
- Inspect minimum and maximum night constraints for prospective guest stays.
- Verify whether specific dates permit check-in or check-out.
- Audit listing vacancy and booking patterns across seasonal windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/airbnb/calendar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.airbnb.com/rooms/12937"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Identifies the target resource based on the action: pass a /rooms/<property_id> URL or property ID for property_detail, reviews, or calendar, or a /users/show/<host_id> URL or host ID for host. Property and host identifiers are not interchangeable. |
| `check_in` | string | No | Sets a compatibility YYYY-MM-DD start date for the calendar action. If start_date is also supplied, start_date takes precedence; providing since overrides both. Querying calendar dates does not initiate a booking. |
| `check_out` | string | No | Sets a compatibility YYYY-MM-DD end date for the calendar action. If end_date is also supplied, end_date takes precedence; providing until overrides both. Querying calendar dates does not hold property availability. |
| `end_date` | string | No | Sets the YYYY-MM-DD end date for calendar availability queries. If omitted, the request falls back to check_out or 30 days from the query date (not start_date plus 30 days). Providing until overrides this parameter. |
| `since` | string | No | Sets a YYYY-MM-DD start date with action-dependent scope: for reviews, it sets the starting review date; for calendar, it sets the date window start and overrides start_date and check_in. |
| `start_date` | string | No | Sets the YYYY-MM-DD start date for calendar availability queries. If omitted, the request falls back to check_in or the current date. Providing since overrides this parameter. |
| `until` | string | No | Sets the YYYY-MM-DD end date for the calendar action and overrides end_date and check_out. This parameter controls calendar date windows and does not filter review publication dates. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "calendar",
  "count": 31,
  "platform": "airbnb",
  "results": [
    {
      "available": false,
      "available_for_checkin": false,
      "available_for_checkout": false,
      "bookable": false,
      "date": "2026-12-27",
      "id": "12937",
      "max_nights": 1125,
      "min_nights": 3,
      "platform": "airbnb"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The executed operation name. |
| `count` | The total number of calendar date entries returned. |
| `platform` | The platform identifier for the listing. |
| `results[].date` | The calendar date in YYYY-MM-DD format. |
| `results[].available` | Indicates whether the listing is available on this date. |
| `results[].available_for_checkin` | Indicates whether guests can begin their stay on this date. |
| `results[].available_for_checkout` | Indicates whether guests can conclude their stay on this date. |
| `results[].bookable` | Indicates whether this specific date is open for booking. |
| `results[].min_nights` | The minimum number of nights required for a reservation covering this date. |
| `results[].max_nights` | The maximum number of nights permitted for a reservation covering this date. |

### Notes

- All date parameters must be formatted as YYYY-MM-DD.
- For the start boundary, 'since' overrides 'start_date', which overrides 'check_in'.
- For the end boundary, 'until' overrides 'end_date', which overrides 'check_out'.
- Pricing and currency attributes may be omitted from certain calendar day records.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/airbnb/calendar.json`](../../../catalog/models/airbnb/calendar.json) · Store page: https://www.sandbase.ai/model/airbnb/calendar
