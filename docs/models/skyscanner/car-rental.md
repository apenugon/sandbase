# Skyscanner Car Rental Search API: pricing, parameters and code examples

`skyscanner/car-rental` · data API · Skyscanner · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/skyscanner.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=skyscanner%2Fcar-rental#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search car rental options across suppliers on Skyscanner using location identifiers and travel dates. Returns vehicle specifications, pick-up desk locations, rental conditions, and provider booking links.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fcar-rental#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fcar-rental#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skyscanner/car-rental", "pick_up_id": "95565041", "pick_up_date": "2027-02-10", "drop_off_date": "2027-02-13"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('skyscanner/car-rental', {'pick_up_id': '95565041', 'pick_up_date': '2027-02-10', 'drop_off_date': '2027-02-13'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("skyscanner/car-rental", {
  "pick_up_id": "95565041",
  "pick_up_date": "2027-02-10",
  "drop_off_date": "2027-02-13"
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
	result, err := c.Run(ctx, "skyscanner/car-rental", sandbase.Params{
		"pick_up_id": "95565041",
		"pick_up_date": "2027-02-10",
		"drop_off_date": "2027-02-13",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/skyscanner/car-rental` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Parameter defines the Skyscanner market of the search: the country the prices and partners are for (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Skyscanner uses uk, not gb,…  |
| `hl` | string |  | Parameter defines the language of the results, as a Skyscanner locale (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United…  |
| `num` | string |  | Parameter defines the number of cars per page. It ranges from 1 to 100. It defaults to 15, like on Skyscanner.  |
| `page` | string |  | Parameter defines the page number of the results (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). A page has 15 cars like on Skyscanner, or the number of the num parameter.  |
| `sort_by` | string |  | Parameter defines the sorting of the results. It defaults to recommended. Available options: recommended - Recommended (default) cheapest - Cheapest distance - Closest  |
| `currency` | string |  | Parameter defines the currency of the returned prices (e.g., USD, EUR, or GBP). It defaults to the currency of the market (USD in the United States).  |
| `driver_age` | string |  | Parameter defines the age of the driver, from 18 to 99. It defaults to 30, like Skyscanner's default for drivers aged 25 to 70. Younger and older drivers can spend more, or get fewer cars.  |
| `pick_up_id` | string | yes | Parameter defines where to pick up the car: an airport, a city, a district, or a train station, with its Skyscanner place ID (e.g., 95565041 for Paris Charles de Gaulle Airport, or 27544008 for London). Find place IDs…  |
| `drop_off_id` | string |  | Parameter defines where to drop off the car, with its Skyscanner place ID (e.g., 95565050 for London Heathrow Airport). It defaults to the pick_up_id.  |
| `pick_up_date` | string | yes | Parameter defines the pick-up date. The format is **YYYY-MM-DD** (e.g., 2027-01-26).  |
| `pick_up_time` | string |  | Parameter defines the pick-up time. The format is **HH:MM** (e.g., 14:30). It defaults to 10:00.  |
| `drop_off_date` | string | yes | Parameter defines the drop-off date. The format is **YYYY-MM-DD** (e.g., 2027-01-29). The drop-off must be later than the pick-up.  |
| `drop_off_time` | string |  | Parameter defines the drop-off time. The format is **HH:MM** (e.g., 18:00). It defaults to 10:00.  |

## Details

This API retrieves rental car options and comparisons across suppliers and booking platforms on Skyscanner. Queries require a pick-up location ID, pick-up date, and drop-off date, with optional settings for driver age, drop-off location, and currency. Each response contains vehicle specifications, location coordinates, supplier ratings, and individual partner deals.

### Use cases

- Compare car rental options across multiple agencies for specific airport or city locations.
- Inspect vehicle specifications such as transmission, seating capacity, and luggage allowances for travel planning.
- Evaluate insurance coverage terms, cancellation rules, and mileage limits among competing rental deals.
- Retrieve direct reservation links for specific car models and partner sites.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/skyscanner/car-rental" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"pick_up_id": "95565041", "pick_up_date": "2027-02-10", "drop_off_date": "2027-02-13"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `pick_up_id` | string | Yes | Parameter defines where to pick up the car: an airport, a city, a district, or a train station, with its Skyscanner place ID (e.g., 95565041 for Paris Charles de Gaulle Airport, or 27544008 for London). Find place IDs in suggestions[].id of the [Skyscanner Autocomplete API](https://serpapi.com/skyscanner-autocomplete-api), with type=car_rental. |
| `drop_off_id` | string | No | Parameter defines where to drop off the car, with its Skyscanner place ID (e.g., 95565050 for London Heathrow Airport). It defaults to the pick_up_id. |
| `gl` | string | No | Parameter defines the Skyscanner market of the search: the country the prices and partners are for (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Skyscanner uses uk, not gb, for the United Kingdom. |
| `hl` | string | No | Parameter defines the language of the results, as a Skyscanner locale (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United States). |
| `currency` | string | No | Parameter defines the currency of the returned prices (e.g., USD, EUR, or GBP). It defaults to the currency of the market (USD in the United States). |
| `pick_up_date` | string | Yes | Parameter defines the pick-up date. The format is **YYYY-MM-DD** (e.g., 2027-01-26). |
| `pick_up_time` | string | No | Parameter defines the pick-up time. The format is **HH:MM** (e.g., 14:30). It defaults to 10:00. |
| `drop_off_date` | string | Yes | Parameter defines the drop-off date. The format is **YYYY-MM-DD** (e.g., 2027-01-29). The drop-off must be later than the pick-up. |
| `drop_off_time` | string | No | Parameter defines the drop-off time. The format is **HH:MM** (e.g., 18:00). It defaults to 10:00. |
| `driver_age` | string | No | Parameter defines the age of the driver, from 18 to 99. It defaults to 30, like Skyscanner's default for drivers aged 25 to 70. Younger and older drivers can spend more, or get fewer cars. |
| `sort_by` | string | No | Parameter defines the sorting of the results. It defaults to recommended. Available options: recommended - Recommended (default) cheapest - Cheapest distance - Closest |
| `num` | string | No | Parameter defines the number of cars per page. It ranges from 1 to 100. It defaults to 15, like on Skyscanner. |
| `page` | string | No | Parameter defines the page number of the results (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). A page has 15 cars like on Skyscanner, or the number of the num parameter. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cars": [
    {
      "bags": 1,
      "car_class": "economy",
      "car_types": [
        "small"
      ],
      "deals": [
        {
          "air_conditioning": true,
          "car_name": "Citroen C3",
          "collision_damage_waiver": true,
          "excess": "$2,144",
          "extracted_excess": 2143.51,
          "extracted_price": 108.53,
          "free_cancellation": true,
          "fuel_policy": "full_to_full",
          "included_mileage": {
            "distance": 750,
            "unit": "km"
          },
          "link": "https://www.skyscanner.com/carhire_deeplink/2.0/vipc/carhi/car/US,en-US,USD/477/477/2027-02-10T10:00:00/2027-02-13T10:00:00/30/cars?channel=website&client_id...",
          "pay_type": "mix_pay",
          "pick_up_type": "desk_in_terminal",
          "price": "$109",
          "provider": "VIPCars",
          "provider_id": "vipc",
          "provider_rating": 4.6,
          "provider_reviews": 78706,
          "score": 8.25,
          "supplier": "Goldcar",
          "theft_protection": true,
          "third_party_cover": true,
          "unlimited_mileage": false
        }
      ],
      "extracted_price": 108.53,
      "name": "Citroen C3",
      "pick_up_location": {
        "airport_code": "CDG",
        "gps_coordinates": {
          "latitude": 49.00900000000001,
          "longitude": 2.552
        },
        "name": "Paris Charles de Gaulle"
      },
      "pick_up_type": "desk_in_terminal",
      "price": "$109",
      "score": 8.25,
      "seats": 5,
      "sipp_code": "EDAN",
      "supplier": "Goldcar",
      "supplier_logo": "https://logos.skyscnr.com/images/carhire/vendors/643.png",
      "thumbnail": "https://logos.skyscnr.com/images/carhire/sippmaps/51198_cc2400_032_KCA.png",
      "transmission": "automatic"
    }
  ],
  "search_information": {
    "extracted_lowest_price": 77.64,
    "lowest_price": "$78",
    "pick_up_location": {
      "airport_code": "CDG",
      "name": "Paris Charles de Gaulle",
      "type": "airport"
    },
    "total_results": 517
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:49 UTC",
    "id": "6b315a49cd93e82066f1dc04",
    "json_endpoint": "https://serpapi.com/searches/-k1xgnELa_mEXP98ufbAL74s8G8Ysfooa3-uwwSSn9g/6b315a49cd93e82066f1dc04.json",
    "markdown_endpoint": "https://serpapi.com/searches/-k1xgnELa_mEXP98ufbAL74s8G8Ysfooa3-uwwSSn9g/6b315a49cd93e82066f1dc04.md",
    "prettify_html_file": "https://serpapi.com/searches/-k1xgnELa_mEXP98ufbAL74s8G8Ysfooa3-uwwSSn9g/6b315a49cd93e82066f1dc04.prettify",
    "processed_at": "2026-12-27 18:34:49 UTC",
    "raw_html_file": "https://serpapi.com/searches/-k1xgnELa_mEXP98ufbAL74s8G8Ysfooa3-uwwSSn9g/6b315a49cd93e82066f1dc04.html",
    "skyscanner_car_rental_url": "https://www.skyscanner.com/carhire/results/95565041/95565041/2027-02-10T10:00/2027-02-13T10:00/30",
    "status": "Success",
    "total_time_taken": 17.3
  },
  "search_parameters": {
    "currency": "USD",
    "driver_age": "30",
    "drop_off_date": "2027-02-13",
    "engine": "skyscanner_car_rental",
    "gl": "us",
    "hl": "en-US",
    "pick_up_date": "2027-02-10",
    "pick_up_id": "95565041"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?currency=USD&driver_age=30&drop_off_date=2027-02-13&engine=skyscanner_car_rental&gl=us&hl=en-US&page=2&pick_up_date=2027-02-1..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cars[].name` | Make and model of the rental vehicle. |
| `cars[].car_class` | Standard classification indicating the vehicle category and size. |
| `cars[].transmission` | Transmission type of the vehicle, such as automatic or manual. |
| `cars[].pick_up_location.airport_code` | IATA code of the airport where the vehicle is collected. |
| `cars[].deals[].provider` | Name of the booking agent or broker offering the rate. |
| `cars[].deals[].fuel_policy` | Fuel rule associated with the offer, such as full to full. |
| `cars[].deals[].link` | Direct URL to access the deal on the provider site. |
| `search_information.total_results` | Total number of car rental offers matching the search criteria. |

### Notes

- Dates must use the YYYY-MM-DD format, and pick-up or drop-off times use 24-hour HH:MM format.
- Location inputs require Skyscanner place IDs representing cities, districts, rail stations, or airports.
- Pagination is controlled using the page parameter, with the num parameter configuring between 1 and 100 results per page.
- The driver_age parameter accepts integer values from 18 to 99 and defaults to 30.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/skyscanner/car-rental.json`](../../../catalog/models/skyscanner/car-rental.json) · Store page: https://www.sandbase.ai/model/skyscanner/car-rental
