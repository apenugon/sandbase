# Skyscanner Hotel Search Results API: pricing, parameters and code examples

`skyscanner/hotels` · data API · Skyscanner · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/skyscanner.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=skyscanner%2Fhotels#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search hotel listings, property details, and partner room rates for specific travel dates using Skyscanner location identifiers.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fhotels#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fhotels#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skyscanner/hotels", "entity_id": "27539733", "check_in_date": "2027-02-10", "check_out_date": "2027-02-12"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('skyscanner/hotels', {'entity_id': '27539733', 'check_in_date': '2027-02-10', 'check_out_date': '2027-02-12'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("skyscanner/hotels", {
  "entity_id": "27539733",
  "check_in_date": "2027-02-10",
  "check_out_date": "2027-02-12"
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
	result, err := c.Run(ctx, "skyscanner/hotels", sandbase.Params{
		"entity_id": "27539733",
		"check_in_date": "2027-02-10",
		"check_out_date": "2027-02-12",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/skyscanner/hotels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Parameter defines the Skyscanner market of the search: the country the prices and partners are for (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Skyscanner uses uk, not gb,…  |
| `hl` | string |  | Parameter defines the language of the results, as a Skyscanner locale (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United…  |
| `page` | string |  | Parameter defines the page number of the results, with 35 hotels per page like on Skyscanner (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.).  |
| `rooms` | string |  | Parameter defines the number of rooms, from 1 (default) to 5. It can't be greater than the number of adults.  |
| `adults` | string |  | Parameter defines the number of adults, from 1 to 10. It defaults to 2.  |
| `sort_by` | string |  | Parameter defines the sorting of the results. It defaults to recommended. Available options: recommended - Recommended (default) top_reviews - Top reviews lowest_price - Lowest price highest_price - Highest price…  |
| `currency` | string |  | Parameter defines the currency of the returned prices (e.g., USD, EUR, or GBP). It defaults to the currency of the market (USD in the United States).  |
| `entity_id` | string | yes | Parameter defines the place to search hotels in. It's the ID of a Skyscanner place: a city, a district, an airport, a region, or a country (e.g., 27539733 for Paris, or 27544008 for London). With the ID of a hotel, the…  |
| `check_in_date` | string | yes | Parameter defines the check-in date. The format is **YYYY-MM-DD** (e.g., 2027-01-26).  |
| `children_ages` | string |  | Parameter defines the age of each child, from 0 to 17. It's a comma-separated list of up to 5 ages (e.g., 5 for one child, or 5,9 for two children).  |
| `check_out_date` | string | yes | Parameter defines the check-out date. The format is **YYYY-MM-DD** (e.g., 2027-01-28). It must be later than check_in_date, at most 90 nights after it, and within 2 years from now.  |

## Details

This endpoint returns hotel availability, review scores, star classifications, and multi-partner price comparisons for target destinations. Queries require a location entity ID along with check-in and check-out dates. Optional parameters filter by guest counts, room requirements, currency, and result sorting.

### Use cases

- Compare lodging rates across different booking partners for specified dates.
- Display hotel locations, star classes, and review summaries in travel portals.
- Track nightly room prices and active discounts across target cities.
- Locate nearby accommodations surrounding a specific hotel or landmark entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/skyscanner/hotels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "27539733", "check_in_date": "2027-02-10", "check_out_date": "2027-02-12"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | Parameter defines the place to search hotels in. It's the ID of a Skyscanner place: a city, a district, an airport, a region, or a country (e.g., 27539733 for Paris, or 27544008 for London). With the ID of a hotel, the hotel comes first, followed by hotels nearby. It's the entity_id of Skyscanner's hotel results URLs. Find place IDs with the [Skyscanner Autocomplete API](https://serpapi.com/skyscanner-autocomplete-api), with type=hotels. |
| `gl` | string | No | Parameter defines the Skyscanner market of the search: the country the prices and partners are for (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Skyscanner uses uk, not gb, for the United Kingdom. |
| `hl` | string | No | Parameter defines the language of the results, as a Skyscanner locale (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United States). |
| `currency` | string | No | Parameter defines the currency of the returned prices (e.g., USD, EUR, or GBP). It defaults to the currency of the market (USD in the United States). |
| `check_in_date` | string | Yes | Parameter defines the check-in date. The format is **YYYY-MM-DD** (e.g., 2027-01-26). |
| `check_out_date` | string | Yes | Parameter defines the check-out date. The format is **YYYY-MM-DD** (e.g., 2027-01-28). It must be later than check_in_date, at most 90 nights after it, and within 2 years from now. |
| `adults` | string | No | Parameter defines the number of adults, from 1 to 10. It defaults to 2. |
| `children_ages` | string | No | Parameter defines the age of each child, from 0 to 17. It's a comma-separated list of up to 5 ages (e.g., 5 for one child, or 5,9 for two children). |
| `rooms` | string | No | Parameter defines the number of rooms, from 1 (default) to 5. It can't be greater than the number of adults. |
| `sort_by` | string | No | Parameter defines the sorting of the results. It defaults to recommended. Available options: recommended - Recommended (default) top_reviews - Top reviews lowest_price - Lowest price highest_price - Highest price most_stars - Most stars fewest_stars - Fewest stars closest - Closest |
| `page` | string | No | Parameter defines the page number of the results, with 35 hotels per page like on Skyscanner (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "properties": [
    {
      "address": "55 Rue Boussingault, 13th Arrondissement , Paris, 75013, France",
      "deal": "10% off",
      "discount": {
        "amount": "$18",
        "extracted_amount": 18.0,
        "percentage": 10
      },
      "extracted_hotel_class": 4,
      "extracted_taxes_and_fees": 51.6,
      "gps_coordinates": {
        "latitude": 48.82590103149414,
        "longitude": 2.3420939445495605
      },
      "highlights": [
        "Near landmarks"
      ],
      "hotel_class": "4 stars",
      "hotel_id": "187769991",
      "images": [
        {
          "original_image": "https://content.skyscnr.com/available/2021049673/2021049673_900x756.jpg",
          "thumbnail": "https://content.skyscnr.com/available/2021049673/2021049673_300x252.jpg"
        }
      ],
      "link": "https://www.skyscanner.com/hotels/france/paris-hotels/hotel-b55/ht-187769991?adults=2&checkin=2027-02-10&checkout=2027-02-12&clicked_details_price=77.0&conte...",
      "location": "13th Arrondissement , Paris",
      "name": "Hôtel B55",
      "offers": [
        {
          "deal": "10% off",
          "discount": {
            "amount": "$18",
            "extracted_amount": 18.0,
            "percentage": 10
          },
          "features": [
            "Non-Refundable"
          ],
          "link": "https://www.skyscanner.com/hotel_deeplink/4.0/US/en-US/USD/h_ct/187769991/2027-02-10/2027-02-12/hotel/hotel/hotels?legacy_provider_id=31&rooms=1&closed_user_...",
          "logo": "https://content.skyscnr.com/m/29797997bb9a3517/original/h_ct.png",
          "partner": "Trip.com",
          "partner_id": "h_ct",
          "rate_per_night": {
            "before_taxes_fees": "$77",
            "extracted_before_taxes_fees": 77.0,
            "extracted_lowest": 77.0,
            "extracted_original_lowest": 86.0,
            "extracted_with_taxes_fees": 102.8,
            "lowest": "$77",
            "original_lowest": "$86",
            "with_taxes_fees": "$103"
          },
          "room": "Double room",
          "total_rate": {
            "before_taxes_fees": "$154",
            "extracted_before_taxes_fees": 154.0,
            "extracted_lowest": 154.0,
            "extracted_original_lowest": 172.0,
            "extracted_with_taxes_fees": 205.6,
            "lowest": "$154",
            "original_lowest": "$172",
            "with_taxes_fees": "$206"
          }
        }
      ],
      "rate_per_night": {
        "before_taxes_fees": "$77",
        "extracted_before_taxes_fees": 77.0,
        "extracted_lowest": 77.0,
        "extracted_original_lowest": 86.0,
        "extracted_with_taxes_fees": 102.8,
        "lowest": "$77",
        "original_lowest": "$86",
        "with_taxes_fees": "$103"
      },
      "rating": 4.4,
      "rating_description": "Very Good",
      "rating_provider": "skyscanner",
      "reviews": 283,
      "taxes": [
        {
          "extracted_price": 15.4,
          "name": "Value Added Tax",
          "price": "$15"
        }
      ],
      "taxes_and_fees": "$52",
      "total_rate": {
        "before_taxes_fees": "$154",
        "extracted_before_taxes_fees": 154.0,
        "extracted_lowest": 154.0,
        "extracted_original_lowest": 172.0,
        "extracted_with_taxes_fees": 205.6,
        "lowest": "$154",
        "original_lowest": "$172",
        "with_taxes_fees": "$206"
      },
      "type": "hotels"
    }
  ],
  "search_information": {
    "destination": "Paris",
    "total_results": 2636
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:38 UTC",
    "id": "6b315a3e3eba3d2a351c568f",
    "json_endpoint": "https://serpapi.com/searches/XGc_W5izK1BojHkxI2x1QFyY-RJfwt3bzdxKVbmPjPc/6b315a3e3eba3d2a351c568f.json",
    "markdown_endpoint": "https://serpapi.com/searches/XGc_W5izK1BojHkxI2x1QFyY-RJfwt3bzdxKVbmPjPc/6b315a3e3eba3d2a351c568f.md",
    "prettify_html_file": "https://serpapi.com/searches/XGc_W5izK1BojHkxI2x1QFyY-RJfwt3bzdxKVbmPjPc/6b315a3e3eba3d2a351c568f.prettify",
    "processed_at": "2026-12-27 18:34:38 UTC",
    "raw_html_file": "https://serpapi.com/searches/XGc_W5izK1BojHkxI2x1QFyY-RJfwt3bzdxKVbmPjPc/6b315a3e3eba3d2a351c568f.html",
    "skyscanner_hotels_url": "https://www.skyscanner.com/hotels/search?entity_id=27539733&checkin=2027-02-10&checkout=2027-02-12&adults=2&rooms=1",
    "status": "Success",
    "total_time_taken": 10.77
  },
  "search_parameters": {
    "adults": 2,
    "check_in_date": "2027-02-10",
    "check_out_date": "2027-02-12",
    "currency": "USD",
    "engine": "skyscanner_hotels",
    "entity_id": "27539733",
    "gl": "us",
    "hl": "en-US",
    "rooms": 1
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?adults=2&check_in_date=2027-02-10&check_out_date=2027-02-12&currency=USD&engine=skyscanner_hotels&entity_id=27539733&gl=us&hl...",
    "other_pages": {
      "2": "https://serpapi.com/search.json?adults=2&check_in_date=2027-02-10&check_out_date=2027-02-12&currency=USD&engine=skyscanner_hotels&entity_id=27539733&gl=us&hl...",
      "3": "https://serpapi.com/search.json?adults=2&check_in_date=2027-02-10&check_out_date=2027-02-12&currency=USD&engine=skyscanner_hotels&entity_id=27539733&gl=us&hl...",
      "76": "https://serpapi.com/search.json?adults=2&check_in_date=2027-02-10&check_out_date=2027-02-12&currency=USD&engine=skyscanner_hotels&entity_id=27539733&gl=us&hl..."
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `properties[].hotel_id` | Unique identifier for the property on Skyscanner. |
| `properties[].name` | Name of the hotel or lodging property. |
| `properties[].address` | Full physical street address of the property. |
| `properties[].hotel_class` | Star classification assigned to the hotel. |
| `properties[].rating` | Average review score given by guests on a five-point scale. |
| `properties[].gps_coordinates.latitude` | Geographic latitude coordinate for the property. |
| `properties[].offers[].partner` | Name of the booking provider offering the listed rate. |
| `properties[].offers[].rate_per_night.lowest` | Lowest available nightly rate from the specified partner. |
| `properties[].total_rate.with_taxes_fees` | Total estimated stay cost including calculated taxes and fees. |

### Notes

- Dates must use the YYYY-MM-DD format, with the stay duration spanning at most 90 nights within a two-year forward window.
- Each response page returns up to 35 lodging properties.
- Destination queries require a valid Skyscanner place or hotel identifier for the entity_id parameter.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/skyscanner/hotels.json`](../../../catalog/models/skyscanner/hotels.json) · Store page: https://www.sandbase.ai/model/skyscanner/hotels
