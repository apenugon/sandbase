# Flipkart Product Search API: pricing, parameters and code examples

`flipkart/search` · data API · Flipkart · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flipkart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flipkart%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Flipkart product listings and retrieve prices, ratings, discounts, and item details. Accepts search keywords or category IDs along with location and filter parameters.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flipkart%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flipkart%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flipkart/search", "q": "iphone"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flipkart/search', {'q': 'iphone'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flipkart/search", {
  "q": "iphone"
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
	result, err := c.Run(ctx, "flipkart/search", sandbase.Params{
		"q": "iphone",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flipkart/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Parameter defines the query you want to search. You can use anything that you would use in a regular Flipkart search (e.g., iphone, running shoes, or atta 5kg). It's required unless category_id is set.  |
| `page` | string |  | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). Flipkart returns 24 or 40 results per page, depending…  |
| `sort` | string |  | Parameter defines the sorting of the results. It defaults to relevance. Available options: relevance - Relevance (default) popularity - Popularity price_asc - Price: low to high price_desc - Price: high to low newest -…  |
| `facet` | string |  | Parameter defines the filters to apply, like Flipkart's filters (e.g., brands, colors, sizes, customer ratings, or discounts). It's a comma-separated list of filter IDs (e.g.,…  |
| `spelling` | string |  | Parameter defines whether to fix the spelling of misspelled queries, like Flipkart. It can be set to true (default) to search for the spelling fix (e.g., iphone for iphnoe), as shown in search_information.spelling_fix,…  |
| `max_price` | string |  | Parameter defines the maximum price of the products, in Indian rupees (e.g., 2000).  |
| `min_price` | string |  | Parameter defines the minimum price of the products, in Indian rupees (e.g., 500). **Like on Flipkart, some products can be priced below it, most of them sponsored.**  |
| `category_id` | string |  | Parameter defines the category to search in, like the sid parameter of Flipkart's URLs (e.g., tyy,4io for Mobiles). It can be used without q to get the products of the category, like browsing it on Flipkart. Category…  |
| `delivery_zip` | string |  | Parameter defines the Indian ZIP code to deliver to (e.g., 110001 for New Delhi), like the delivery location selected on Flipkart. It's used for the delivery dates and the availability of the products. Without it,…  |

## Details

This endpoint returns organic product listings, category trees, active filters, and popular products from Flipkart. It requires either a text query or a category identifier. Optional parameters allow filtering by price range, facet values, sorting preferences, and delivery postal codes.

### Use cases

- Track competitor pricing and discount percentages across specific electronics categories.
- Monitor item availability and delivery timelines for distinct Indian postal codes.
- Aggregate customer review counts and star rating distributions for consumer sentiment analysis.
- Build a catalog comparison tool that evaluates brand offerings and specifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flipkart/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "iphone"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Parameter defines the query you want to search. You can use anything that you would use in a regular Flipkart search (e.g., iphone, running shoes, or atta 5kg). It's required unless category_id is set. |
| `delivery_zip` | string | No | Parameter defines the Indian ZIP code to deliver to (e.g., 110001 for New Delhi), like the delivery location selected on Flipkart. It's used for the delivery dates and the availability of the products. Without it, Flipkart doesn't show delivery dates. |
| `category_id` | string | No | Parameter defines the category to search in, like the sid parameter of Flipkart's URLs (e.g., tyy,4io for Mobiles). It can be used without q to get the products of the category, like browsing it on Flipkart. Category IDs are available in categories[].id of the results. |
| `sort` | string | No | Parameter defines the sorting of the results. It defaults to relevance. Available options: relevance - Relevance (default) popularity - Popularity price_asc - Price: low to high price_desc - Price: high to low newest - Newest first discount - Discount **Like on Flipkart, discount is available for some searches only (e.g., headphones), and searches in a category without q have no relevance: Flipkart then sorts the results its default way.** |
| `facet` | string | No | Parameter defines the filters to apply, like Flipkart's filters (e.g., brands, colors, sizes, customer ratings, or discounts). It's a comma-separated list of filter IDs (e.g., facets.brand%5B%5D=PUMA,facets.rating%5B%5D=4%E2%98%85+%26+above for PUMA and 4★ & above). Filter IDs are available in filters[].options[].id of the results. |
| `min_price` | string | No | Parameter defines the minimum price of the products, in Indian rupees (e.g., 500). **Like on Flipkart, some products can be priced below it, most of them sponsored.** |
| `max_price` | string | No | Parameter defines the maximum price of the products, in Indian rupees (e.g., 2000). |
| `spelling` | string | No | Parameter defines whether to fix the spelling of misspelled queries, like Flipkart. It can be set to true (default) to search for the spelling fix (e.g., iphone for iphnoe), as shown in search_information.spelling_fix, or false to search for the query as typed, like the **Show results for iphnoe instead** link on Flipkart. |
| `page` | string | No | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, 3 is the 3rd page of results, etc.). Flipkart returns 24 or 40 results per page, depending on the category, and up to 1,000 results per search: up to 41 pages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buying_guide": {
    "link": "https://www.flipkart.com/buying-guide/mobiles?sid=tyy,4io",
    "title": "Mobiles buying guide"
  },
  "categories": [
    {
      "id": "tyy",
      "link": "https://www.flipkart.com/mobiles-accessories/pr?sid=tyy&q=iphone",
      "serpapi_link": "https://serpapi.com/search.json?category_id=tyy&engine=flipkart&q=iphone",
      "title": "Mobiles & Accessories"
    }
  ],
  "filters": [
    {
      "id": "network_type",
      "name": "Network Type",
      "options": [
        {
          "id": "facets.network_type%5B%5D=5G",
          "name": "5G",
          "serpapi_link": "https://serpapi.com/search.json?engine=flipkart&facet=facets.network_type%255B%255D%3D5G&q=iphone"
        }
      ]
    }
  ],
  "organic_results": [
    {
      "badges": [
        "Bestseller"
      ],
      "benefit": "1 year warranty by APPLE",
      "brand": "Apple",
      "discount": "10% off",
      "extracted_discount": 10,
      "extracted_old_price": 99900,
      "extracted_price": 89100,
      "flipkart_assured": true,
      "highlights": [
        "256 GB ROM"
      ],
      "link": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK&lid=LSTMOBHQV9YCUG4ZQZKIDTZAG&marketplace=FLIPKART&q=iphone&sto...",
      "link_clean": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
      "offers": [
        "Upto ₹63,000 Off on Exchange"
      ],
      "old_price": "₹99,900",
      "position": 1,
      "price": "₹89,100",
      "product_id": "MOBHQV9YCUG4ZQZK",
      "rating": 4.6,
      "ratings": [
        {
          "count": 2216,
          "stars": 1
        }
      ],
      "ratings_count": 54188,
      "reviews": 3701,
      "serpapi_flipkart_product_link": "https://serpapi.com/search.json?engine=flipkart_product&product_id=MOBHQV9YCUG4ZQZK",
      "thumbnail": "https://rukminim2.flixcart.com/image/312/312/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70",
      "thumbnails": [
        "https://rukminim2.flixcart.com/image/312/312/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70"
      ],
      "title": "Apple iPhone 17 (Black, 256 GB)",
      "warranty": "Apple One (1) Year Limited Warranty"
    }
  ],
  "popular_products": {
    "products": [
      {
        "extracted_price": 79900,
        "highlights": [
          "256 GB ROM"
        ],
        "link": "https://www.flipkart.com/apple-iphone-17e-soft-pink-256-gb/p/itm35757475b7892?pid=MOBHQV9YGA23XAFA&marketplace=FLIPKART",
        "most_helpful_review": {
          "author": "Hardik  Parekh",
          "date": "4 months ago",
          "rating": 5,
          "text": "iPhone 17e — Short-term review\nOverall: 8.5/10 👍\n🔋 Battery: Excellent, easily lasts a full day.\n⚡ Performance: Very fast; A19 is more than enough.\n📱 Display:...",
          "title": "Fabulous!",
          "verified_purchase": true
        },
        "most_recent_review": {
          "author": "Vaitheeswaran R",
          "date": "2 months ago",
          "rating": 4,
          "text": "Best choice if you wish to upgrade from iPhone X,11,12,13,14. If you don’t care much about camera features like ultra-wide, cinematic mode and notch display,...",
          "title": "Pretty good",
          "verified_purchase": true
        },
        "position": 1,
        "price": "₹79,900",
        "product_id": "MOBHQV9YGA23XAFA",
        "rating": 4.5,
        "ratings": [
          {
            "count": 32,
            "stars": 1
          }
        ],
        "ratings_count": 599,
        "reviews": 64,
        "serpapi_flipkart_product_link": "https://serpapi.com/search.json?engine=flipkart_product&product_id=MOBHQV9YGA23XAFA",
        "thumbnail": "https://rukminim2.flixcart.com/image/312/312/xif0q/mobile/x/f/5/-original-imahqvadcpvrhbeh.jpeg?q=70",
        "title": "Apple iPhone 17e (Soft Pink, 256 GB)"
      }
    ],
    "title": "Reviews for Popular Mobiles"
  },
  "price_list": {
    "products": [
      {
        "extracted_price": 130900,
        "link": "https://www.flipkart.com/apple-iphone-17-pro-cosmic-orange-256-gb/p/itm76fe37ca9ea8c?pid=MOBHFN6YR8HF5BQ9&lid=LSTMOBHFN6YR8HF5BQ9QOBG1S&marketplace=FLIPKART",
        "position": 1,
        "price": "Rs. 130900",
        "title": "Apple iPhone 17 Pro (Cosmic Orange, 256 GB)"
      }
    ],
    "title": "Mobiles Price List",
    "updated_at": "2026-12-28"
  },
  "search_information": {
    "query_displayed": "iphone",
    "total_results": 428
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:33:59 UTC",
    "flipkart_url": "https://www.flipkart.com/search?q=iphone",
    "id": "6b315a179f4a3732958da775",
    "json_endpoint": "https://serpapi.com/searches/I6pblH2YJt6Mx-42Yv6wR1-2j5bQ7r6MdbVW1yA-6v8/6b315a179f4a3732958da775.json",
    "markdown_endpoint": "https://serpapi.com/searches/I6pblH2YJt6Mx-42Yv6wR1-2j5bQ7r6MdbVW1yA-6v8/6b315a179f4a3732958da775.md",
    "processed_at": "2026-12-27 18:33:59 UTC",
    "raw_html_file": "https://serpapi.com/searches/I6pblH2YJt6Mx-42Yv6wR1-2j5bQ7r6MdbVW1yA-6v8/6b315a179f4a3732958da775.html",
    "status": "Success",
    "total_time_taken": 1.06
  },
  "search_parameters": {
    "engine": "flipkart",
    "q": "iphone"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=flipkart&page=2&q=iphone",
    "other_pages": {
      "10": "https://serpapi.com/search.json?engine=flipkart&page=10&q=iphone",
      "11": "https://serpapi.com/search.json?engine=flipkart&page=11&q=iphone",
      "2": "https://serpapi.com/search.json?engine=flipkart&page=2&q=iphone",
      "3": "https://serpapi.com/search.json?engine=flipkart&page=3&q=iphone",
      "4": "https://serpapi.com/search.json?engine=flipkart&page=4&q=iphone",
      "5": "https://serpapi.com/search.json?engine=flipkart&page=5&q=iphone",
      "6": "https://serpapi.com/search.json?engine=flipkart&page=6&q=iphone",
      "7": "https://serpapi.com/search.json?engine=flipkart&page=7&q=iphone",
      "8": "https://serpapi.com/search.json?engine=flipkart&page=8&q=iphone",
      "9": "https://serpapi.com/search.json?engine=flipkart&page=9&q=iphone"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].product_id` | The unique product identifier assigned by Flipkart. |
| `organic_results[].title` | The full listing title of the product. |
| `organic_results[].extracted_price` | The current selling price as a numeric value. |
| `organic_results[].extracted_discount` | The discount percentage applied to the original price. |
| `organic_results[].rating` | The average customer rating score out of 5 stars. |
| `organic_results[].ratings_count` | The total number of user ratings submitted for the listing. |
| `organic_results[].highlights` | A list of key product specifications and features. |
| `categories[].id` | The category identifier used for narrowing search results. |

### Notes

- Either q or category_id must be provided to run a search.
- Pagination returns 24 or 40 results per page up to a maximum of 1,000 results across 41 pages.
- Setting delivery_zip returns location-specific product availability and delivery estimates.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flipkart/search.json`](../../../catalog/models/flipkart/search.json) · Store page: https://www.sandbase.ai/model/flipkart/search
