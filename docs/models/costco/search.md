# Costco Product Search API: pricing, parameters and code examples

`costco/search` · data API · Costco · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/costco.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=costco%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search for products on Costco by keyword or category to retrieve matching items, pricing, inventory availability, ratings, and filter facets.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=costco%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=costco%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "costco/search", "q": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('costco/search', {'q': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("costco/search", {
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
	result, err := c.Run(ctx, "costco/search", sandbase.Params{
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

Same call via the path form: `POST /v1/api/costco/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Parameter defines the search query. You can use anything that you would use in a regular Costco search (e.g., coffee, paper towels, or Kirkland Signature). **q or category is required.**  |
| `ps` | string |  | Parameter defines the number of results per page, from 1 to 120. It defaults to 24, as on costco.com.  |
| `page` | string |  | Parameter defines the page number of the results, from 1 (default) to 17895697 (e.g., 1 is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.).  |
| `sort_by` | string |  | Parameter defines the sorting order of the results. It defaults to best_match. top_rated and newest are only on costco.com and costco.ca, and brand_a_to_z and best_sellers only on the business sites. Available options:…  |
| `category` | string |  | Parameter defines the Costco category to search in, as in the category page URL (e.g., coffee-espresso-makers for https://www.costco.com/coffee-espresso-makers.html). It can be used with or without q. The Category…  |
| `language` | string |  | Parameter defines the language of the results. It defaults to en_US on costco.com and costcobusinessdelivery.com, and to en_CA on costco.ca and costcobusinesscentre.ca, which also support fr_CA (French).  |
| `store_id` | string |  | Parameter defines the Costco warehouse, like My Warehouse of a Costco search. Its value is the 1 to 5 digit warehouse number, as in the warehouse page URL (e.g., 110 for https://www.costco.com/w/-/wa/issaquah/110).…  |
| `max_price` | string |  | Parameter defines the highest price of the results as an integer between 0 and 99999999 (must be greater than or equal to min_price), in the currency of the Costco site (e.g., 100).  |
| `min_price` | string |  | Parameter defines the lowest price of the results as an integer between 0 and 99999999, in the currency of the Costco site: US dollars on costco.com and costcobusinessdelivery.com, Canadian dollars on costco.ca and…  |
| `refinement` | string |  | Parameter defines the filters to apply, like the refinement parameter of a Costco search URL. Its value is key=value, with , between the values of a key and \ \| \ \| between keys (e.g., brands=Kirkland Signature\ \| \ \|…  |
| `delivery_zip` | string |  | Parameter defines the ZIP code to deliver to, like the Delivery Location of a Costco search: a 5-digit US ZIP code optionally followed by ZIP+4 on costco.com (e.g., 10001 or 98027-1234), or a Canadian postal code on…  |
| `costco_domain` | string |  | Parameter defines the Costco site to use. It defaults to costco.com. Available options: costco.com - United States (default) costco.ca - Canada costcobusinessdelivery.com - United States (Business)…  |

## Details

This API returns product listings, pricing details, delivery statuses, and filter options from Costco search queries. Requests require either a text search term or a category identifier, with optional settings for warehouse location, delivery postal code, and sorting. Results can be localized across standard and business storefronts in the United States and Canada.

### Use cases

- Monitor warehouse inventory and delivery availability across specific postal codes.
- Track promotional discounts and product pricing changes over time.
- Compare customer review scores and feedback counts across various product categories.
- Extract structured filter facets such as departments and delivery programs for catalog browsing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/costco/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Parameter defines the search query. You can use anything that you would use in a regular Costco search (e.g., coffee, paper towels, or Kirkland Signature). **q or category is required.** |
| `costco_domain` | string | No | Parameter defines the Costco site to use. It defaults to costco.com. Available options: costco.com - United States (default) costco.ca - Canada costcobusinessdelivery.com - United States (Business) costcobusinesscentre.ca - Canada (Business) |
| `language` | string | No | Parameter defines the language of the results. It defaults to en_US on costco.com and costcobusinessdelivery.com, and to en_CA on costco.ca and costcobusinesscentre.ca, which also support fr_CA (French). |
| `delivery_zip` | string | No | Parameter defines the ZIP code to deliver to, like the Delivery Location of a Costco search: a 5-digit US ZIP code optionally followed by ZIP+4 on costco.com (e.g., 10001 or 98027-1234), or a Canadian postal code on costco.ca (e.g., M5V 3L9). It changes which products can be delivered and their delivery availability. It defaults to 98027 on costco.com and M4V 2H7 on costco.ca. The business sites don't support it. |
| `store_id` | string | No | Parameter defines the Costco warehouse, like My Warehouse of a Costco search. Its value is the 1 to 5 digit warehouse number, as in the warehouse page URL (e.g., 110 for https://www.costco.com/w/-/wa/issaquah/110). Head to [Costco warehouse locations](https://www.costco.com/w/-/locations) to find a warehouse. It changes warehouse prices and availability, and the Buy In Warehouse and Pick-Up filters. It defaults to the closest warehouse to delivery_zip, or to 110 (Issaquah, WA) on costco.com and 1316 (Thorncliffe Park, ON) on costco.ca. On the business sites, it's the 1 to 5 digit number of a Costco Business Center (e.g., 115 for the Lynnwood Business Center, or 595 for the Scarborough Business Centre), which adds its prices and availability. Without it, the business sites don't show prices. |
| `sort_by` | string | No | Parameter defines the sorting order of the results. It defaults to best_match. top_rated and newest are only on costco.com and costco.ca, and brand_a_to_z and best_sellers only on the business sites. Available options: best_match - Best match (default) price_high_to_low - Price (high to low) price_low_to_high - Price (low to high) top_rated - Ratings (high to low) newest - Newest brand_a_to_z - Brand (A to Z) best_sellers - Best sellers |
| `category` | string | No | Parameter defines the Costco category to search in, as in the category page URL (e.g., coffee-espresso-makers for https://www.costco.com/coffee-espresso-makers.html). It can be used with or without q. The Category options in filters of the JSON results have a serpapi_link to the search in that category. |
| `refinement` | string | No | Parameter defines the filters to apply, like the refinement parameter of a Costco search URL. Its value is key=value, with , between the values of a key and \ / \ / between keys (e.g., brands=Kirkland Signature\ / \ / rating=(4,5)\ / \ / price=(25,50)). price values must be integer ranges and rating values can have decimals (e.g., rating=(4.5,5)), with the upper bound greater than or equal to the lower bound; multiple rating ranges must overlap. mdoPickup=true requires a location with a distribution pickup center. The business sites only support the keys of their own filters. Each option in filters of the JSON results has its value, and a serpapi_link to the search with that option applied. |
| `min_price` | string | No | Parameter defines the lowest price of the results as an integer between 0 and 99999999, in the currency of the Costco site: US dollars on costco.com and costcobusinessdelivery.com, Canadian dollars on costco.ca and costcobusinesscentre.ca (e.g., 25). |
| `max_price` | string | No | Parameter defines the highest price of the results as an integer between 0 and 99999999 (must be greater than or equal to min_price), in the currency of the Costco site (e.g., 100). |
| `page` | string | No | Parameter defines the page number of the results, from 1 (default) to 17895697 (e.g., 1 is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). |
| `ps` | string | No | Parameter defines the number of results per page, from 1 to 120. It defaults to 24, as on costco.com. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": [
    {
      "key": "Category",
      "value": [
        {
          "count": 53,
          "link": "https://www.costco.com/appliances.html?keyword=coffee",
          "name": "Appliances",
          "serpapi_link": "https://serpapi.com/search.json?category=appliances&device=desktop&engine=costco&q=coffee"
        }
      ]
    }
  ],
  "organic_results": [
    {
      "badges": [
        "2-Day Delivery"
      ],
      "delivery_availability": "Available",
      "extracted_price": 20.99,
      "link": "https://www.costco.com/p/-/kirkland-signature-colombian-coffee-dark-roast-3-lbs/100361434",
      "position": 1,
      "price": "$20.99",
      "product_id": "100361434",
      "promotion": "$4 OFF",
      "rating": 4.7688,
      "reviews": 9358,
      "thumbnail": "https://gdx-assets.costco.com/adobe/assets/urn:aaid:aem:0900b973-9c82-4620-b41a-1d05021ca1f0/as/100361434-847__1.avif?width=350&height=350&fit=contain",
      "title": "Kirkland Signature Colombian Coffee, Dark Roast, 3 lbs",
      "warehouse_availability": "In Stock"
    }
  ],
  "search_information": {
    "location": {
      "postal_code": "98027",
      "store_id": "110",
      "store_name": "Issaquah"
    },
    "organic_results_state": "Results for exact spelling",
    "total_results": 586
  },
  "search_metadata": {
    "costco_url": "https://www.costco.com/s?keyword=coffee",
    "created_at": "2026-12-27 18:33:55 UTC",
    "id": "6b315a13708a3701a606fd7d",
    "json_endpoint": "https://serpapi.com/searches/6sTSuYsihHefkrRdY2cpV4NZXBjSxZVWM2fQFunR_HM/6b315a13708a3701a606fd7d.json",
    "markdown_endpoint": "https://serpapi.com/searches/6sTSuYsihHefkrRdY2cpV4NZXBjSxZVWM2fQFunR_HM/6b315a13708a3701a606fd7d.md",
    "prettify_html_file": "https://serpapi.com/searches/6sTSuYsihHefkrRdY2cpV4NZXBjSxZVWM2fQFunR_HM/6b315a13708a3701a606fd7d.prettify",
    "processed_at": "2026-12-27 18:33:55 UTC",
    "raw_html_file": "https://serpapi.com/searches/6sTSuYsihHefkrRdY2cpV4NZXBjSxZVWM2fQFunR_HM/6b315a13708a3701a606fd7d.html",
    "status": "Success",
    "total_time_taken": 0.69
  },
  "search_parameters": {
    "device": "desktop",
    "engine": "costco",
    "q": "coffee"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?device=desktop&engine=costco&page=2&q=coffee",
    "other_pages": {
      "10": "https://serpapi.com/search.json?device=desktop&engine=costco&page=10&q=coffee",
      "11": "https://serpapi.com/search.json?device=desktop&engine=costco&page=11&q=coffee",
      "2": "https://serpapi.com/search.json?device=desktop&engine=costco&page=2&q=coffee",
      "3": "https://serpapi.com/search.json?device=desktop&engine=costco&page=3&q=coffee",
      "4": "https://serpapi.com/search.json?device=desktop&engine=costco&page=4&q=coffee",
      "5": "https://serpapi.com/search.json?device=desktop&engine=costco&page=5&q=coffee",
      "6": "https://serpapi.com/search.json?device=desktop&engine=costco&page=6&q=coffee",
      "7": "https://serpapi.com/search.json?device=desktop&engine=costco&page=7&q=coffee",
      "8": "https://serpapi.com/search.json?device=desktop&engine=costco&page=8&q=coffee",
      "9": "https://serpapi.com/search.json?device=desktop&engine=costco&page=9&q=coffee"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].title` | The full name of the listed product. |
| `organic_results[].product_id` | The unique item identifier assigned by Costco. |
| `organic_results[].price` | The formatted product price string including currency symbol. |
| `organic_results[].rating` | The average customer review rating on a five-point scale. |
| `organic_results[].reviews` | The total count of customer reviews submitted for the item. |
| `organic_results[].delivery_availability` | The shipping availability status for the requested postal code. |
| `organic_results[].warehouse_availability` | The in-store inventory status at the selected warehouse location. |
| `filters[].key` | The facet or refinement category name available for narrowing search results. |

### Notes

- Either q or category is required for every search request.
- Setting store_id and delivery_zip adjusts local warehouse inventory, pricing, and available delivery methods.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/costco/search.json`](../../../catalog/models/costco/search.json) · Store page: https://www.sandbase.ai/model/costco/search
