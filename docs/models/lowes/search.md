# Lowe's Product Search API: pricing, parameters and code examples

`lowes/search` · data API · Lowe's · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lowe-s.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lowes%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search product listings across Lowes.com using search queries, location constraints, and category filters. Returns matched products, pricing, ratings, fulfillment methods, and category facets.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lowes%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lowes%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lowes/search", "search_term": "cordless drill kit"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lowes/search', {'search_term': 'cordless drill kit'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lowes/search", {
  "search_term": "cordless drill kit"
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
	result, err := c.Run(ctx, "lowes/search", sandbase.Params{
		"search_term": "cordless drill kit",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lowes/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | string |  | Value is used to get the items on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Lowe's returns up to 25 pages of results.  |
| `rating` | string |  | Parameter filters the results to products rated at least this many stars. Available options: 1 to 5. **Lowe's applies this filter itself and may include a few products rated slightly lower (e.g. 3.8 for 4).**  |
| `store_id` | string |  | Store ID to filter the products by a specific Lowe's store. Head to [Lowe's Stores Locations](https://serpapi.com/lowes-stores) for a full list of supported stores.  |
| `zip_code` | string |  | 5-digit US ZIP Code used to scope availability, pricing, and the selected store. When store_id is not set, the nearest Lowe's store to the ZIP Code is used. **When used with store_id, zip_code must be that store's ZIP…  |
| `max_price` | string |  | Parameter defines the highest price of products to include. Accepts dollars with up to 2 decimal places (e.g. 80 or 79.99).  |
| `min_price` | string |  | Parameter defines the lowest price of products to include. Accepts dollars with up to 2 decimal places (e.g. 20 or 19.99).  |
| `refinement` | string |  | Parameter is used to refine the results. You can pass the value of a category/subcategory, filter option, or visual filter. Multiple values are separated by commas (e.g. 4294612886,982555940). [Refinement…  |
| `search_term` | string | yes | Parameter defines the search query. You can use anything that you would use in a regular Lowes.com search. **Parameter length can not exceed 500 characters.**  |
| `sort_method` | string |  | Parameter defines results sorted by different options. Available options: featured - Top Sellers (default) bestSellers - Most Popular priceLowToHigh - Price (Low to High) priceHighToLow - Price (High to Low)…  |
| `only_on_sale` | string |  | Set to true to filter the results to only items that are on sale. Defaults to false. **Requires store_id or zip_code.**  |
| `free_shipping` | string |  | Set to true to only include products with free delivery. Defaults to false. **Requires store_id or zip_code.**  |
| `include_out_of_stock` | string |  | Set to true to allow out of stock items to be included in the results. Defaults to false.  |

## Details

Retrieve search results from Lowes.com matching specific keywords, store locations, or ZIP codes. The endpoint provides product metadata, pricing discounts, customer ratings, and facet filters. Responses include pagination links to browse additional result pages.

### Use cases

- Track competitor inventory and current pricing for hardware tools across regional stores.
- Monitor brand placement and customer ratings for power tool lines.
- Collect local product fulfillment options including delivery and in-store pickup availability.
- Identify discount promotions and temporary savings across construction categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lowes/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"search_term": "cordless drill kit"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `search_term` | string | Yes | Parameter defines the search query. You can use anything that you would use in a regular Lowes.com search. **Parameter length can not exceed 500 characters.** |
| `store_id` | string | No | Store ID to filter the products by a specific Lowe's store. Head to [Lowe's Stores Locations](https://serpapi.com/lowes-stores) for a full list of supported stores. |
| `zip_code` | string | No | 5-digit US ZIP Code used to scope availability, pricing, and the selected store. When store_id is not set, the nearest Lowe's store to the ZIP Code is used. **When used with store_id, zip_code must be that store's ZIP Code, as listed in [Lowe's Stores Locations](https://serpapi.com/lowes-stores).** |
| `sort_method` | string | No | Parameter defines results sorted by different options. Available options: featured - Top Sellers (default) bestSellers - Most Popular priceLowToHigh - Price (Low to High) priceHighToLow - Price (High to Low) highestRated - Highest Rated newestArrivals - New Arrivals **priceLowToHigh and priceHighToLow require store_id or zip_code.** |
| `refinement` | string | No | Parameter is used to refine the results. You can pass the value of a category/subcategory, filter option, or visual filter. Multiple values are separated by commas (e.g. 4294612886,982555940). [Refinement values](https://serpapi.com/lowes-filtering) can be obtained from the API response. |
| `rating` | string | No | Parameter filters the results to products rated at least this many stars. Available options: 1 to 5. **Lowe's applies this filter itself and may include a few products rated slightly lower (e.g. 3.8 for 4).** |
| `min_price` | string | No | Parameter defines the lowest price of products to include. Accepts dollars with up to 2 decimal places (e.g. 20 or 19.99). |
| `max_price` | string | No | Parameter defines the highest price of products to include. Accepts dollars with up to 2 decimal places (e.g. 80 or 79.99). |
| `only_on_sale` | string | No | Set to true to filter the results to only items that are on sale. Defaults to false. **Requires store_id or zip_code.** |
| `free_shipping` | string | No | Set to true to only include products with free delivery. Defaults to false. **Requires store_id or zip_code.** |
| `include_out_of_stock` | string | No | Set to true to allow out of stock items to be included in the results. Defaults to false. |
| `page` | string | No | Value is used to get the items on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Lowe's returns up to 25 pages of results. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "name": "Departments",
      "product_count": 390,
      "subcategories": [
        {
          "link": "https://www.lowes.com/pl/power-tools/4294607842",
          "name": "Power Tools",
          "product_count": 331,
          "value": "4294607842"
        }
      ],
      "value": "4294937087"
    }
  ],
  "filters": [
    {
      "name": "Top Deals",
      "options": [
        {
          "count": 20,
          "name": "Instant Savings",
          "value": "982555943"
        }
      ]
    }
  ],
  "pagination": {
    "current": 1,
    "next": "https://www.lowes.com/search?searchTerm=cordless+drill+kit&offset=24",
    "other_pages": {
      "2": "https://www.lowes.com/search?searchTerm=cordless+drill+kit&offset=24",
      "3": "https://www.lowes.com/search?searchTerm=cordless+drill+kit&offset=48",
      "4": "https://www.lowes.com/search?searchTerm=cordless+drill+kit&offset=72",
      "5": "https://www.lowes.com/search?searchTerm=cordless+drill+kit&offset=96"
    },
    "total_pages": 17
  },
  "products": [
    {
      "badges": [
        "Bestseller"
      ],
      "brand": "DEWALT",
      "categories": [
        {
          "id": "100694",
          "name": "COMBO_KITS"
        }
      ],
      "discount_ends_at": "2026-12-30T00:00:00.000Z",
      "discount_starts_at": "2026-12-10T00:00:00.000Z",
      "fulfillment": {
        "delivery": {
          "available": true,
          "free": true
        },
        "pickup": {
          "available": false
        }
      },
      "image": "https://mobileimages.lowes.com/productimages/70b71a35-ec81-4af7-9f58-c8d4aa3889f6/113889747.jpeg",
      "item_number": "5220849",
      "link": "https://www.lowes.com/pd/DEWALT-20V-MAX-2-Tool-Brushless-Power-Tool-Combo-Kit-with-Soft-Case-2-Batteries-and-Charger-Included/5014148639",
      "marketing_bullets": [
        "Over 2-in shorter in length** at 6.38-in (tool head length only) to tackle tough jobs"
      ],
      "model_number": "DCK227D2",
      "percentage_off": 40.0,
      "position": 1,
      "price": 149.0,
      "price_saving": 100.0,
      "price_was": 249.0,
      "product_id": "5014148639",
      "rating": 4.6,
      "reviews": 1018,
      "shipping_promotions": [
        {
          "name": "Free Parcel Shipping $25 Guest Customers - UPS",
          "type": "ExtOrderLevelFixedShippingDiscount"
        }
      ],
      "specifications": {
        "battery_voltage": "20-volt max",
        "number_of_batteries_included": "2"
      },
      "thumbnails": [
        "https://mobileimages.lowes.com/productimages/bf1e4c26-a4a4-4aec-ba04-19746463921e/113889748.jpeg"
      ],
      "title": "20V MAX 2-Tool Brushless Power Tool Combo Kit with Soft Case (2-Batteries and Charger Included)",
      "videos": [
        {
          "description": "Explore the power of 20V tools for construction. Ideal for heavy-duty tasks with ergonomic design and long-lasting battery life.",
          "duration": 32065,
          "imported_date": "05/27/2025",
          "link": "https://cdnapisec.kaltura.com/p/4215793/sp/421579300/playManifest/entryId/1_uesoxuz3/format/applehttp/protocol/https",
          "thumbnail": "https://mobileimages.lowes.com/productimages/cac4d1ae-0474-40bc-978f-d944ad60508e/DW-Lowes-Product-Spot-30sec-16x9-EN-VCV2_thumbnail.jpg",
          "title": "Efficient Construction with Versatile Power Tools"
        }
      ]
    }
  ],
  "search_information": {
    "partial_match": false,
    "results_state": "Results for exact spelling",
    "sponsored_results": 3,
    "total_results": 390
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:34 UTC",
    "id": "6b315a3acf5e48b3627a49b0",
    "json_endpoint": "https://serpapi.com/searches/di83Hv2tcPYUDDiS2rcaHDpcAgW7llZkVQ8yCXrSmpE/6b315a3acf5e48b3627a49b0.json",
    "lowes_url": "https://www.lowes.com/search?searchTerm=cordless+drill+kit",
    "markdown_endpoint": "https://serpapi.com/searches/di83Hv2tcPYUDDiS2rcaHDpcAgW7llZkVQ8yCXrSmpE/6b315a3acf5e48b3627a49b0.md",
    "prettify_html_file": "https://serpapi.com/searches/di83Hv2tcPYUDDiS2rcaHDpcAgW7llZkVQ8yCXrSmpE/6b315a3acf5e48b3627a49b0.prettify",
    "processed_at": "2026-12-27 18:34:34 UTC",
    "raw_html_file": "https://serpapi.com/searches/di83Hv2tcPYUDDiS2rcaHDpcAgW7llZkVQ8yCXrSmpE/6b315a3acf5e48b3627a49b0.html",
    "status": "Success",
    "total_time_taken": 0.37
  },
  "search_parameters": {
    "engine": "lowes",
    "search_term": "cordless drill kit"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=lowes&page=2&search_term=cordless+drill+kit",
    "next_link": "https://serpapi.com/search.json?engine=lowes&page=2&search_term=cordless+drill+kit",
    "other_pages": {
      "2": "https://serpapi.com/search.json?engine=lowes&page=2&search_term=cordless+drill+kit",
      "3": "https://serpapi.com/search.json?engine=lowes&page=3&search_term=cordless+drill+kit",
      "4": "https://serpapi.com/search.json?engine=lowes&page=4&search_term=cordless+drill+kit",
      "5": "https://serpapi.com/search.json?engine=lowes&page=5&search_term=cordless+drill+kit"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `products[].product_id` | The unique numerical identifier for the product on Lowe's. |
| `products[].title` | The full commercial name of the listed item. |
| `products[].brand` | The manufacturer or brand name of the product. |
| `products[].price` | The current selling price of the item in US dollars. |
| `products[].price_was` | The original selling price before discounts or promotions were applied. |
| `products[].rating` | The average customer review score on a 5-star scale. |
| `products[].fulfillment.delivery.available` | Indicates whether the product qualifies for home delivery. |
| `pagination.total_pages` | The total number of result pages available for the given search query. |
| `filters[].options[].value` | The identifier used to apply refinement filters on subsequent searches. |

### Notes

- Search terms must not exceed 500 characters in length.
- Price sorting, sale filters, and free shipping filters require a store_id or zip_code parameter.
- Lowe's returns up to 25 pages of search results per query.
- When combining store_id and zip_code, the postal code must match the assigned location of the store.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lowes/search.json`](../../../catalog/models/lowes/search.json) · Store page: https://www.sandbase.ai/model/lowes/search
