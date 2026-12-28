# Expedia Car Rental Quotes API: pricing, parameters and code examples

`expedia/car-rental` · data API · Expedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/expedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=expedia%2Fcar-rental#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search car rental quotes, vehicle categories, and vendor rates on Expedia using location keywords or car search URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Fcar-rental#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=expedia%2Fcar-rental#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "expedia/car-rental", "keyword": "Las Vegas, Nevada, United States of America"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('expedia/car-rental', {'keyword': 'Las Vegas, Nevada, United States of America'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("expedia/car-rental", {
  "keyword": "Las Vegas, Nevada, United States of America"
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
	result, err := c.Run(ctx, "expedia/car-rental", sandbase.Params{
		"keyword": "Las Vegas, Nevada, United States of America",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/expedia/car-rental` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies the hotel destination for search actions or the pick-up location or full Expedia carsearch URL for car_rental. When a full URL is provided for car_rental, its embedded parameters override standalone date…  |
| `check_in` | string |  | Serves as a compatibility alias for car_rental pick-up dates and is evaluated only when pick_up_date is omitted. It does not filter hotel check-in dates on this endpoint.  |
| `check_out` | string |  | Serves as a compatibility alias for car_rental drop-off dates and is evaluated only when drop_off_date is omitted. It does not filter hotel check-out dates on this endpoint.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `pick_up_date` | string |  | Specifies the car rental pick-up date using YYYY-MM-DD format and takes precedence over check_in. If omitted, default timing is set to 30 days from today with a 2-day duration. Rental queries fix pick-up and drop-off…  |
| `drop_off_date` | string |  | Specifies the car rental drop-off date using YYYY-MM-DD format. If a pick-up date is provided without a drop-off date, the system defaults to the same day, so an explicit later date should be provided. Omitting the…  |

## Details

This endpoint retrieves available rental vehicles, rates, agency names, and vehicle features from Expedia. It requires a pick-up destination keyword or a direct Expedia car search URL. Dates accept standard YYYY-MM-DD formats, while pick-up and drop-off times are fixed at 10:30 AM.

### Use cases

- Compare daily and total rental rates across rental car agencies for a specific city.
- Monitor vehicle availability and categories for upcoming travel windows.
- Integrate car rental quotes and vehicle specifications into travel itinerary planners.
- Extract vehicle attributes such as seating capacity and door count for transportation research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/expedia/car-rental" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Las Vegas, Nevada, United States of America"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the hotel destination for search actions or the pick-up location or full Expedia carsearch URL for car_rental. When a full URL is provided for car_rental, its embedded parameters override standalone date inputs. It does not query flight availability. |
| `check_in` | string | No | Serves as a compatibility alias for car_rental pick-up dates and is evaluated only when pick_up_date is omitted. It does not filter hotel check-in dates on this endpoint. |
| `check_out` | string | No | Serves as a compatibility alias for car_rental drop-off dates and is evaluated only when drop_off_date is omitted. It does not filter hotel check-out dates on this endpoint. |
| `drop_off_date` | string | No | Specifies the car rental drop-off date using YYYY-MM-DD format. If a pick-up date is provided without a drop-off date, the system defaults to the same day, so an explicit later date should be provided. Omitting the pick-up date causes default date pairs to override a standalone drop-off date. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `pick_up_date` | string | No | Specifies the car rental pick-up date using YYYY-MM-DD format and takes precedence over check_in. If omitted, default timing is set to 30 days from today with a 2-day duration. Rental queries fix pick-up and drop-off times at 10:30 AM, so arbitrary time slot availability cannot be assumed. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "car_rental",
  "count": 20,
  "next_page_token": "pt1.9B4CRUk-zxIh-NavgIxbMYPC0CvQrrCASBWFZtvG2Jxvux8bIC2of39pDu4M9YVlMVlWB96fpZpgOhT1magrBparS0zS-7LFrIY56ZDo7TlX8uIeNpaXufhMjp7ox692QChBKg2LQ7jxXQ1l3ZSoQCt6Q...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "expedia",
  "results": [
    {
      "attributes": [
        "5"
      ],
      "currency": "USD",
      "drop_off_date": "2027-01-28",
      "drop_off_location": "Las Vegas, Nevada, United States of America",
      "drop_off_time": "1030AM",
      "id": "bc29de16-db3a-4d1d-a550-241fd6e41ffc",
      "image_url": "https://mediaim.expedia.com/cars/38/ed568fe7-113a-4d68-aaca-b49a42a6ff7a.jpg?impolicy=resizecrop&ra=fit&rh=165&rw=165",
      "pick_up_date": "2027-01-26",
      "pick_up_location": "Las Vegas, Nevada, United States of America",
      "pick_up_time": "1030AM",
      "platform": "expedia",
      "price": "$52.99",
      "price_total": "$157.15",
      "price_total_value": 157.15,
      "price_value": 52.99,
      "rating": 0,
      "rating_scale": 10,
      "title": "Mazda CX-50 or similar",
      "url": "https://www.expedia.com/carsearch/details?date1=1%2F26%2F2027&date2=1%2F28%2F2027&time1=1030AM&time2=1030AM&dpln=178276&locn=Las+Vegas%2C+Nevada%2C+United+St...",
      "vehicle_category": "Midsize SUV",
      "vendor_name": "Payless"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Name and model description of the available vehicle. |
| `results[].vendor_name` | Name of the car rental agency offering the vehicle. |
| `results[].vehicle_category` | Vehicle classification, such as Midsize SUV or Midsize Special. |
| `results[].price_value` | Estimated daily rental rate as a numeric float value. |
| `results[].price_total_value` | Total estimated cost for the entire rental duration as a numeric float value. |
| `results[].currency` | Currency code for the returned price values. |
| `results[].attributes[]` | Vehicle features and capacity details such as passenger count and air conditioning. |
| `results[].pick_up_date` | Rental pick-up date in YYYY-MM-DD format. |
| `results[].drop_off_date` | Rental drop-off date in YYYY-MM-DD format. |
| `next_page_token` | Token passed in subsequent requests to retrieve the next page of results. |

### Notes

- Dates must follow YYYY-MM-DD format; omitting pick_up_date defaults to 30 days ahead with a 2-day duration.
- Rental queries fix pick-up and drop-off times to 10:30 AM.
- Pagination uses page_token, which remains valid for 24 hours and is null on the last page.
- The limit parameter controls row count between 1 and 100, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/expedia/car-rental.json`](../../../catalog/models/expedia/car-rental.json) · Store page: https://www.sandbase.ai/model/expedia/car-rental
