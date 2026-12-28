# Uber Eats Store and Restaurant Search API: pricing, parameters and code examples

`uber-eats/search` · data API · Uber Eats · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/uber-eats.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=uber-eats%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search for restaurants and retail stores on Uber Eats using query terms and geographic locations. Returns store information including ratings, review counts, delivery times, and GPS coordinates.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=uber-eats%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=uber-eats%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uber-eats/search", "q": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uber-eats/search', {'q': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("uber-eats/search", {
  "q": "coffee"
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
	result, err := c.Run(ctx, "uber-eats/search", sandbase.Params{
		"q": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/uber-eats/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the search query. You can use anything that you would use in a regular Uber Eats search (e.g., coffee, pizza, or milk). Uber Eats accepts queries of up to 200 bytes: 200 characters in English, fewer…  |
| `lat` | string |  | Parameter defines the GPS latitude of the place to search stores around (e.g., 40.8667291). It's required with lon, and can't be used with location.  |
| `lon` | string |  | Parameter defines the GPS longitude of the place to search stores around (e.g., -73.9210574). It's required with lat, and can't be used with location.  |
| `page` | string |  | Parameter defines the page number of the results (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Each page covers 80 stores. **With pickup, there's a single page, as Uber Eats…  |
| `snap` | string |  | Parameter defines whether to only show the stores accepting SNAP EBT, like the SNAP filter of Uber Eats in the United States. It can be set to true or false (default). It can't be used with pickup.  |
| `deals` | string |  | Parameter defines whether to only show the stores with offers (e.g., Buy 1, get 1), like the Offers filter of Uber Eats. It can be set to true or false (default).  |
| `locale` | string |  | Parameter defines the country and language of the Uber Eats site to search on, like in its URLs (e.g., pl-en for Poland in English, as in ubereats.com/pl-en). The text of the results and the links of the stores are in…  |
| `pickup` | string |  | Parameter defines whether to only show the stores offering pickup, with their pickup time and distance instead of their delivery time and fee, like switching Uber Eats from Delivery to Pickup. It can be set to true or…  |
| `fastest` | string |  | Parameter defines whether to only show the stores delivering in under 30 minutes, like the Under 30 min filter of Uber Eats. It can be set to true or false (default).  |
| `sort_by` | string |  | Parameter defines the order of the stores, like the Sort filter of Uber Eats. Uber Eats sorts the stores of each page separately, and puts the stores that take orders first. delivery_time can't be used with pickup, and…  |
| `location` | string |  | Parameter defines the place to search stores around, like the delivery address set on Uber Eats (e.g., Austin, Texas, United States or Warsaw, Masovian Voivodeship, Poland). The search uses the GPS coordinates of the…  |
| `min_rating` | string |  | Parameter defines the minimum rating of the stores, like the Rating filter of Uber Eats. Available options: 3 - 3+ 3.5 - 3.5+ 4 - 4+ 4.5 - 4.5+ 5 - 5  |
| `store_type` | string |  | Parameter defines the type of stores to search. By default, Uber Eats searches all types of stores, and for some product searches (e.g., dog food), it returns the stores of grocery. grocery covers grocery, convenience,…  |
| `price_range` | string |  | Parameter defines the price ranges of the stores, like the Price filter of Uber Eats. Several price ranges are separated by commas (e.g., 1,2). It can't be used with store_type grocery or alcohol, as Uber Eats has no…  |
| `best_overall` | string |  | Parameter defines whether to only show the stores Uber Eats rates the best, like the Best overall filter of Uber Eats. It can be set to true or false (default). It can't be used with store_type grocery or alcohol, as…  |
| `max_delivery_fee` | string |  | Parameter defines the maximum delivery fee of the stores, as one of the 4 steps of the Delivery fee filter of Uber Eats. The amounts of the steps depend on the country (e.g., $2, $3, $4, and $4+ in the United States),…  |
| `benefits_eligible` | string |  | Parameter defines whether to only show the stores accepting benefits cards, like the Benefits eligible filter of Uber Eats in the United States. It can be set to true or false (default). It can't be used with pickup.  |

## Details

This API retrieves store and restaurant listings from Uber Eats based on search queries and target locations. Responses include operational details such as delivery time estimates, customer ratings, store identifiers, and geographic coordinates. Callers can refine queries with parameters for store categories, minimum ratings, sorting preferences, and delivery fee thresholds.

### Use cases

- Compare estimated delivery arrival times across local restaurants for specific food items.
- Monitor merchant ratings and review counts across different neighborhoods in a city.
- Extract available search filters and promotional tags for market analysis in delivery zones.
- Aggregate geographic coordinates and links for stores offering specific retail or grocery goods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uber-eats/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "New York, New York, United States", "q": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the search query. You can use anything that you would use in a regular Uber Eats search (e.g., coffee, pizza, or milk). Uber Eats accepts queries of up to 200 bytes: 200 characters in English, fewer in other scripts. |
| `location` | string | No | Parameter defines the place to search stores around, like the delivery address set on Uber Eats (e.g., Austin, Texas, United States or Warsaw, Masovian Voivodeship, Poland). The search uses the GPS coordinates of the location, so a city or a neighborhood works best. Defaults to New York, New York, United States. Head to the [/locations.json API](https://serpapi.com/locations-api) for the supported locations. **It can't be used with lat and lon.** |
| `lat` | string | No | Parameter defines the GPS latitude of the place to search stores around (e.g., 40.8667291). It's required with lon, and can't be used with location. |
| `lon` | string | No | Parameter defines the GPS longitude of the place to search stores around (e.g., -73.9210574). It's required with lat, and can't be used with location. |
| `locale` | string | No | Parameter defines the country and language of the Uber Eats site to search on, like in its URLs (e.g., pl-en for Poland in English, as in ubereats.com/pl-en). The text of the results and the links of the stores are in this locale. Without it, the search is on the United States site in English. Head to the [Uber Eats locales](https://serpapi.com/uber-eats-locales) page for the supported locales. |
| `store_type` | string | No | Parameter defines the type of stores to search. By default, Uber Eats searches all types of stores, and for some product searches (e.g., dog food), it returns the stores of grocery. grocery covers grocery, convenience, pet, and flower stores, retail covers stores like Ace Hardware or Staples, and alcohol covers the stores selling alcohol. It can't be used with pickup, as Uber Eats shows all types of stores for pickup. Available options: all - All (default) restaurant - Restaurant grocery - Grocery retail - Retail alcohol - Alcohol |
| `sort_by` | string | No | Parameter defines the order of the stores, like the Sort filter of Uber Eats. Uber Eats sorts the stores of each page separately, and puts the stores that take orders first. delivery_time can't be used with pickup, and distance can only be used with it. With pickup, Uber Eats returns the same order for rating as for distance. rating can't be used with store_type grocery or alcohol, as Uber Eats doesn't sort these stores by rating. Defaults to recommended. Available options: recommended - Recommended (default) rating - Rating delivery_time - Earliest arrival distance - Distance |
| `min_rating` | string | No | Parameter defines the minimum rating of the stores, like the Rating filter of Uber Eats. Available options: 3 - 3+ 3.5 - 3.5+ 4 - 4+ 4.5 - 4.5+ 5 - 5 |
| `max_delivery_fee` | string | No | Parameter defines the maximum delivery fee of the stores, as one of the 4 steps of the Delivery fee filter of Uber Eats. The amounts of the steps depend on the country (e.g., $2, $3, $4, and $4+ in the United States), and are in the filters of the results. It can't be used with pickup. Available options: 1 - 1st step (lowest fee) 2 - 2nd step 3 - 3rd step 4 - 4th step (highest fee) |
| `price_range` | string | No | Parameter defines the price ranges of the stores, like the Price filter of Uber Eats. Several price ranges are separated by commas (e.g., 1,2). It can't be used with store_type grocery or alcohol, as Uber Eats has no Price filter for these stores. Available options: 1 - $ 2 - $$ 3 - $$$ 4 - $$$$ |
| `deals` | string | No | Parameter defines whether to only show the stores with offers (e.g., Buy 1, get 1), like the Offers filter of Uber Eats. It can be set to true or false (default). |
| `fastest` | string | No | Parameter defines whether to only show the stores delivering in under 30 minutes, like the Under 30 min filter of Uber Eats. It can be set to true or false (default). |
| `pickup` | string | No | Parameter defines whether to only show the stores offering pickup, with their pickup time and distance instead of their delivery time and fee, like switching Uber Eats from Delivery to Pickup. It can be set to true or false (default). |
| `best_overall` | string | No | Parameter defines whether to only show the stores Uber Eats rates the best, like the Best overall filter of Uber Eats. It can be set to true or false (default). It can't be used with store_type grocery or alcohol, as Uber Eats has no Best overall filter for these stores. |
| `benefits_eligible` | string | No | Parameter defines whether to only show the stores accepting benefits cards, like the Benefits eligible filter of Uber Eats in the United States. It can be set to true or false (default). It can't be used with pickup. |
| `snap` | string | No | Parameter defines whether to only show the stores accepting SNAP EBT, like the SNAP filter of Uber Eats in the United States. It can be set to true or false (default). It can't be used with pickup. |
| `page` | string | No | Parameter defines the page number of the results (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Each page covers 80 stores. **With pickup, there's a single page, as Uber Eats doesn't load more stores for pickup.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": [
    {
      "name": "Offers",
      "options": [
        {
          "deals": true,
          "name": "Offers",
          "serpapi_link": "https://serpapi.com/search.json?deals=true&engine=uber_eats&location=New+York%2C+New+York%2C+United+States&q=coffee"
        }
      ]
    }
  ],
  "organic_results": [
    {
      "delivery_time": "49 min",
      "delivery_time_minutes": {
        "max": 78,
        "min": 49
      },
      "gps_coordinates": {
        "latitude": 40.6509,
        "longitude": -74.0049
      },
      "link": "https://www.ubereats.com/store/juice-salad-476-40th-street/87KmhTBDUWy0YJhWT30jng",
      "rating": 4.9,
      "reviews": 12,
      "reviews_original": "12",
      "store_id": "f3b2a685-3043-516c-b460-98564f7d239e",
      "thumbnail": "https://tb-static.uber.com/prod/image-proc/processed_images/a9438280369bc3a942237399cdf9e8e0/63d18745892c100be9e4ef3c560c9204.jpeg",
      "title": "Juice Salad (476 40th Street)"
    }
  ],
  "search_information": {
    "currency": "USD",
    "query_displayed": "coffee",
    "total_results": 805
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:35:21 UTC",
    "id": "6b315a6957be58fd3d969984",
    "json_endpoint": "https://serpapi.com/searches/K1o4kxqUtMKIQwZoxKDmdr13Z2IW3kH2irl7jDgOtUA/6b315a6957be58fd3d969984.json",
    "markdown_endpoint": "https://serpapi.com/searches/K1o4kxqUtMKIQwZoxKDmdr13Z2IW3kH2irl7jDgOtUA/6b315a6957be58fd3d969984.md",
    "prettify_html_file": "https://serpapi.com/searches/K1o4kxqUtMKIQwZoxKDmdr13Z2IW3kH2irl7jDgOtUA/6b315a6957be58fd3d969984.prettify",
    "processed_at": "2026-12-27 18:35:21 UTC",
    "raw_html_file": "https://serpapi.com/searches/K1o4kxqUtMKIQwZoxKDmdr13Z2IW3kH2irl7jDgOtUA/6b315a6957be58fd3d969984.html",
    "status": "Success",
    "total_time_taken": 1.04,
    "uber_eats_url": "https://www.ubereats.com/search?pl=JTdCJTIyYWRkcmVzcyUyMiUzQSUyMk5ldyUyMFlvcmslMjIlMkMlMjJsYXRpdHVkZSUyMiUzQTQwLjcxMjc4MzclMkMlMjJsb25naXR1ZGUlMjIlM0EtNzQuMD..."
  },
  "search_parameters": {
    "engine": "uber_eats",
    "location_requested": "New York, New York, United States",
    "location_used": "New York,New York,United States",
    "q": "coffee"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=uber_eats&location=New+York%2C+New+York%2C+United+States&page=2&q=coffee"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `filters[].name` | Name of the filter category available for refining search results. |
| `organic_results[].store_id` | Unique identifier assigned to the store on Uber Eats. |
| `organic_results[].title` | Display name of the restaurant or store. |
| `organic_results[].delivery_time` | Estimated delivery duration formatted as a readable string. |
| `organic_results[].delivery_time_minutes.min` | Minimum estimated delivery time in minutes. |
| `organic_results[].rating` | Average customer rating score for the store. |
| `organic_results[].reviews` | Total count of customer reviews received by the store. |
| `organic_results[].gps_coordinates.latitude` | GPS latitude coordinate of the store. |
| `search_information.total_results` | Total count of matching stores found for the query. |

### Notes

- Specify either a location text string or both lat and lon coordinates; using location together with lat and lon is not supported.
- Search queries accept up to 200 bytes, which allows up to 200 characters in English and fewer in non-Latin scripts.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uber-eats/search.json`](../../../catalog/models/uber-eats/search.json) · Store page: https://www.sandbase.ai/model/uber-eats/search
