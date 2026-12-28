# O'Reilly Auto Parts Product Search API: pricing, parameters and code examples

`oreilly-auto-parts/search` · data API · O'Reilly Auto Parts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/o-reilly-auto-parts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=oreilly-auto-parts%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search O'Reilly Auto Parts catalog by keywords, vehicle identifiers, or part numbers to retrieve matching items, store availability, and pricing.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=oreilly-auto-parts%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=oreilly-auto-parts%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oreilly-auto-parts/search", "q": "brake pads"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oreilly-auto-parts/search', {'q': 'brake pads'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("oreilly-auto-parts/search", {
  "q": "brake pads"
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
	result, err := c.Run(ctx, "oreilly-auto-parts/search", sandbase.Params{
		"q": "brake pads",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/oreilly-auto-parts/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search. You can use anything that you would use in a regular O'Reilly Auto Parts search (e.g., brake pads, 5w-30 oil, or a part number like 26PUV).  |
| `page` | string |  | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). O'Reilly returns up to 24 results per page, and up to…  |
| `sort` | string |  | Parameter defines the sorting of the results. It defaults to relevance. Available options: relevance - Relevance (default) price_high - Price: high to low price_low - Price: low to high best_selling - Best selling…  |
| `facet` | string |  | Parameter defines the filters to apply (e.g., brands, categories, availability, or the attributes of the parts). It's a list of filters separated by \ \| \ \| (e.g., Brands:Bosch\ \| \ \| Availability:STORE_PICKUP).…  |
| `store_id` | string |  | Parameter defines the O'Reilly Auto Parts store to get prices and availability for. The store ID is the store number at the end of the store's page URL on O'Reilly (e.g.,…  |
| `vehicle_id` | string |  | Parameter defines the vehicle to get parts that fit, like the vehicle selected on O'Reilly (e.g., 130919 for a 2015 Honda Civic). The vehicle ID is the number after /v/a/ in the URL of O'Reilly's pages once a vehicle…  |

## Details

This endpoint returns catalog search results from O'Reilly Auto Parts, including part numbers, local store availability, fulfillment options, and product specifications. Queries require a search term, with optional parameters for store location, vehicle fitment codes, and facets. Results also provide promotional discount details, customer review ratings, and pagination links.

### Use cases

- Compare local parts inventory across specific store locations before placing an order.
- Verify vehicle fitment compatibility for replacement components like brake pads or filters.
- Retrieve current retail prices and available discounts for automotive maintenance supplies.
- Track customer ratings, review counts, and technical specifications for catalog analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oreilly-auto-parts/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "brake pads", "store_id": "135"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search. You can use anything that you would use in a regular O'Reilly Auto Parts search (e.g., brake pads, 5w-30 oil, or a part number like 26PUV). |
| `store_id` | string | No | Parameter defines the O'Reilly Auto Parts store to get prices and availability for. The store ID is the store number at the end of the store's page URL on O'Reilly (e.g., https://locations.oreillyauto.com/en-us/fl/temple-terrace/autoparts-6463.html). It defaults to 135 (Springfield, MO), the store closest to O'Reilly's headquarters. |
| `vehicle_id` | string | No | Parameter defines the vehicle to get parts that fit, like the vehicle selected on O'Reilly (e.g., 130919 for a 2015 Honda Civic). The vehicle ID is the number after /v/a/ in the URL of O'Reilly's pages once a vehicle is selected (e.g., https://www.oreillyauto.com/search/v/a/130919/automotive-car-2015-honda-civic?q=wiper+blades). |
| `sort` | string | No | Parameter defines the sorting of the results. It defaults to relevance. Available options: relevance - Relevance (default) price_high - Price: high to low price_low - Price: low to high best_selling - Best selling brand - Brand |
| `facet` | string | No | Parameter defines the filters to apply (e.g., brands, categories, availability, or the attributes of the parts). It's a list of filters separated by \ / \ / (e.g., Brands:Bosch\ / \ / Availability:STORE_PICKUP). Filters are available in filters[].options[].facet of the results when include_filters is set to true. |
| `page` | string | No | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). O'Reilly returns up to 24 results per page, and up to 20 pages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic_results": [
    {
      "category": "Brake Pads",
      "deals": [
        {
          "description": "Get a set of BrakeBest Select Pro or Import Direct brake pads when you purchase (2) BrakeBest Select Pro or Import Direct rotors.",
          "end_date": "2026-12-31",
          "terms": "Get a set of BrakeBest Select Pro or Import Direct brake pads when you purchase (2) BrakeBest Select Pro or Import Direct rotors Sales tax not included. Disc...",
          "title": "FREE* with Purchase of 2 Rotors"
        }
      ],
      "extracted_price": 69.99,
      "fulfillment": {
        "free_shipping": true,
        "in_stock": false,
        "pickup": true,
        "pickup_time": "by 3:25 PM today",
        "shipping": true
      },
      "line_code": "BB",
      "link": "https://www.oreillyauto.com/detail/c/brakebest-select-brake-pads/brakes/brake-pads---shoes/brake-pads/a99314144bb6/brakebest-select-ceramic-brake-pads/bsg0/s...",
      "part_number": "SC1001",
      "price": "$69.99",
      "product_id": "BSG0-SC1001",
      "rating": 4.3,
      "reviews": 3,
      "serpapi_link": "https://serpapi.com/search.json?engine=oreilly_auto_parts_product&product_id=BSG0-SC1001&store_id=135",
      "specifications": [
        {
          "name": "Brake Pad Material",
          "value": "Ceramic"
        }
      ],
      "thumbnail": "https://images-prod.oreillyauto.com/parts/img/medium/obb/orly_sc1001_202_ang_primary.jpg",
      "title": "BrakeBest Select Ceramic Brake Pads",
      "unit_of_measure": "per Set",
      "warranty": "Limited Lifetime Warranty"
    }
  ],
  "search_information": {
    "category": "Brake Pads",
    "query_displayed": "brake pads",
    "store_address": "1425 N Kansas Expressway, Springfield, MO 65802",
    "store_id": "135",
    "total_results": 8120
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:23 UTC",
    "id": "6b315a2fb9252eb381bfc009",
    "json_endpoint": "https://serpapi.com/searches/-b8Hrq_eOMjyBpGkexTPlktXOiEpNV6Q0Dbuz6iV-Kw/6b315a2fb9252eb381bfc009.json",
    "markdown_endpoint": "https://serpapi.com/searches/-b8Hrq_eOMjyBpGkexTPlktXOiEpNV6Q0Dbuz6iV-Kw/6b315a2fb9252eb381bfc009.md",
    "oreilly_auto_parts_url": "https://www.oreillyauto.com/search?q=brake+pads",
    "prettify_html_file": "https://serpapi.com/searches/-b8Hrq_eOMjyBpGkexTPlktXOiEpNV6Q0Dbuz6iV-Kw/6b315a2fb9252eb381bfc009.prettify",
    "processed_at": "2026-12-27 18:34:23 UTC",
    "raw_html_file": "https://serpapi.com/searches/-b8Hrq_eOMjyBpGkexTPlktXOiEpNV6Q0Dbuz6iV-Kw/6b315a2fb9252eb381bfc009.html",
    "status": "Success",
    "total_time_taken": 1.51
  },
  "search_parameters": {
    "engine": "oreilly_auto_parts",
    "q": "brake pads",
    "store_id": "135"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=2&q=brake+pads&store_id=135",
    "other_pages": {
      "10": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=10&q=brake+pads&store_id=135",
      "11": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=11&q=brake+pads&store_id=135",
      "2": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=2&q=brake+pads&store_id=135",
      "3": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=3&q=brake+pads&store_id=135",
      "4": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=4&q=brake+pads&store_id=135",
      "5": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=5&q=brake+pads&store_id=135",
      "6": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=6&q=brake+pads&store_id=135",
      "7": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=7&q=brake+pads&store_id=135",
      "8": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=8&q=brake+pads&store_id=135",
      "9": "https://serpapi.com/search.json?engine=oreilly_auto_parts&page=9&q=brake+pads&store_id=135"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].part_number` | The manufacturer or distributor part number for the item. |
| `organic_results[].extracted_price` | The numeric item price in US dollars. |
| `organic_results[].fulfillment.in_stock` | Indicates whether the item is currently in stock. |
| `organic_results[].fulfillment.pickup` | Indicates whether in-store pickup is available for the selected location. |
| `organic_results[].deals[].title` | The headline title of an active promotional offer. |
| `organic_results[].specifications[].value` | The recorded specification value for a given part attribute. |
| `organic_results[].rating` | The average customer review score on a five-point scale. |
| `search_information.total_results` | The total count of items matching the search query. |

### Notes

- Search queries accept freeform text, brand names, or specific part numbers.
- Each page delivers up to 24 results across a maximum limit of 20 pages.
- Specifying store_id targets local inventory and pickup options, defaulting to store 135 when omitted.
- Adding vehicle_id restricts returned parts to items verified to fit that vehicle configuration.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oreilly-auto-parts/search.json`](../../../catalog/models/oreilly-auto-parts/search.json) · Store page: https://www.sandbase.ai/model/oreilly-auto-parts/search
