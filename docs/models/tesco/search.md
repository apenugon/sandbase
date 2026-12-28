# Tesco Product Search API: pricing, parameters and code examples

`tesco/search` · data API · Tesco · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tesco.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tesco%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Tesco grocery stores across multiple regions to retrieve product listings, current prices, promotional offers, and customer ratings.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tesco%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tesco%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tesco/search", "q": "Coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tesco/search', {'q': 'Coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tesco/search", {
  "q": "Coffee"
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
	result, err := c.Run(ctx, "tesco/search", sandbase.Params{
		"q": "Coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tesco/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Tesco search (e.g., milk, coffee beans, or chléb).  |
| `num` | string |  | Parameter defines the number of results per page. It can be set to 24 (default) or 48.  |
| `page` | string |  | Parameter defines the page number of the results (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.).  |
| `facet` | string |  | Parameter defines the filters to apply, like Tesco's filters (e.g., New, Special Offers, categories, brands, or dietary needs). It's a list of filter IDs separated by \ \| \ \| (e.g., offer:true\ \| \ \| category:Baby &…  |
| `sort_by` | string |  | Parameter defines the sorting of the results. It defaults to relevance. Available options: relevance - Relevance (default) price_low_to_high - Price: low to high price_high_to_low - Price: high to low  |
| `tesco_domain` | string |  | Parameter defines the Tesco online shop to search, which sets the country, language, and currency of the results. It defaults to tesco.com. Available options: tesco.com - United Kingdom (default) tesco.ie - Ireland…  |

## Details

This endpoint returns product listings, promotional offers, customer review scores, and pricing details from Tesco online grocery stores. It requires a text search query and supports regional domain selection for the UK, Ireland, the Czech Republic, Hungary, and Slovakia. You can also specify sorting preferences, page numbers, and facet filter parameters.

### Use cases

- Track grocery retail prices and loyalty discounts across product categories.
- Monitor product availability and average customer review scores for specific brands.
- Collect GTIN barcodes and normalized unit prices for catalog integration.
- Compare product selections and pricing differences across UK and Central European stores.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tesco/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "Coffee", "tesco_domain": "tesco.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search. You can use anything that you would use in a regular Tesco search (e.g., milk, coffee beans, or chléb). |
| `tesco_domain` | string | No | Parameter defines the Tesco online shop to search, which sets the country, language, and currency of the results. It defaults to tesco.com. Available options: tesco.com - United Kingdom (default) tesco.ie - Ireland nakup.itesco.cz - Czech Republic bevasarlas.tesco.hu - Hungary potravinydomov.itesco.sk - Slovakia |
| `sort_by` | string | No | Parameter defines the sorting of the results. It defaults to relevance. Available options: relevance - Relevance (default) price_low_to_high - Price: low to high price_high_to_low - Price: high to low |
| `facet` | string | No | Parameter defines the filters to apply, like Tesco's filters (e.g., New, Special Offers, categories, brands, or dietary needs). It's a list of filter IDs separated by \ / \ / (e.g., offer:true\ / \ / category:Baby & Toddler for Special Offers in Baby & Toddler, or brands:Cadbury\ / \ / brands:TESCO for both brands). Filter IDs are available in filters[].options[].id of the results. **On tesco.com, like on Tesco, one category applies at a time, with its parent categories (e.g., category:Groceries & Essentials__Fresh Food).** |
| `page` | string | No | Parameter defines the page number of the results (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). |
| `num` | string | No | Parameter defines the number of results per page. It can be set to 24 (default) or 48. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": [
    {
      "name": "New",
      "options": [
        {
          "count": 5,
          "id": "new:true",
          "name": "New",
          "serpapi_link": "https://serpapi.com/search.json?engine=tesco&facet=new%3Atrue&q=Coffee&tesco_domain=tesco.com"
        }
      ]
    }
  ],
  "organic_results": [
    {
      "badges": [
        "Clubcard Price"
      ],
      "brand": "NESCAFE",
      "categories": [
        "Groceries & Essentials"
      ],
      "extracted_price": 7.8,
      "extracted_price_unit": 41.05,
      "gtin": "08445291847248",
      "link": "https://www.tesco.com/shop/en-GB/products/320671136",
      "offers": [
        {
          "clubcard": true,
          "description": "£5.75 Save 25% Clubcard Price",
          "end_date": "2027-01-18",
          "price_unit": "£30.26/kg",
          "start_date": "2026-12-17"
        }
      ],
      "price": "£7.80",
      "price_unit": "£41.05/kg",
      "product_id": "320671136",
      "rating": 4.6,
      "reviews": 442,
      "serpapi_link": "https://serpapi.com/search.json?engine=tesco_product&product_id=320671136&tesco_domain=tesco.com",
      "sponsored": true,
      "thumbnail": "https://digitalcontent.api.tesco.com/v2/media/ghs/1d87f960-af3b-479d-9b23-78ad6cbefdcc/e5a88487-751a-40d5-a2df-e22386d84a01_110670554.jpeg?h=225&w=225",
      "title": "Nescafe Gold Blend Decaf Instant Coffee 190g"
    }
  ],
  "search_information": {
    "organic_results_state": "Results for exact spelling",
    "query_displayed": "Coffee",
    "total_results": 364
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:50 UTC",
    "id": "6b315a4a895c9c70be37926a",
    "json_endpoint": "https://serpapi.com/searches/r8-JujDRQQt5XxCI9azXj1NqgLhywsT-BeC327eEFi4/6b315a4a895c9c70be37926a.json",
    "markdown_endpoint": "https://serpapi.com/searches/r8-JujDRQQt5XxCI9azXj1NqgLhywsT-BeC327eEFi4/6b315a4a895c9c70be37926a.md",
    "prettify_html_file": "https://serpapi.com/searches/r8-JujDRQQt5XxCI9azXj1NqgLhywsT-BeC327eEFi4/6b315a4a895c9c70be37926a.prettify",
    "processed_at": "2026-12-27 18:34:50 UTC",
    "raw_html_file": "https://serpapi.com/searches/r8-JujDRQQt5XxCI9azXj1NqgLhywsT-BeC327eEFi4/6b315a4a895c9c70be37926a.html",
    "status": "Success",
    "tesco_url": "https://www.tesco.com/shop/en-GB/search?query=Coffee",
    "total_time_taken": 1.29
  },
  "search_parameters": {
    "engine": "tesco",
    "q": "Coffee",
    "tesco_domain": "tesco.com"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=tesco&page=2&q=Coffee&tesco_domain=tesco.com",
    "other_pages": {
      "10": "https://serpapi.com/search.json?engine=tesco&page=10&q=Coffee&tesco_domain=tesco.com",
      "11": "https://serpapi.com/search.json?engine=tesco&page=11&q=Coffee&tesco_domain=tesco.com",
      "2": "https://serpapi.com/search.json?engine=tesco&page=2&q=Coffee&tesco_domain=tesco.com",
      "3": "https://serpapi.com/search.json?engine=tesco&page=3&q=Coffee&tesco_domain=tesco.com",
      "4": "https://serpapi.com/search.json?engine=tesco&page=4&q=Coffee&tesco_domain=tesco.com",
      "5": "https://serpapi.com/search.json?engine=tesco&page=5&q=Coffee&tesco_domain=tesco.com",
      "6": "https://serpapi.com/search.json?engine=tesco&page=6&q=Coffee&tesco_domain=tesco.com",
      "7": "https://serpapi.com/search.json?engine=tesco&page=7&q=Coffee&tesco_domain=tesco.com",
      "8": "https://serpapi.com/search.json?engine=tesco&page=8&q=Coffee&tesco_domain=tesco.com",
      "9": "https://serpapi.com/search.json?engine=tesco&page=9&q=Coffee&tesco_domain=tesco.com"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].product_id` | Unique product identifier assigned by Tesco. |
| `organic_results[].title` | Display name and packaging size of the product. |
| `organic_results[].brand` | Brand or manufacturer name of the item. |
| `organic_results[].price` | Formatted retail price including the local currency symbol. |
| `organic_results[].price_unit` | Calculated price per standardized unit of weight or volume. |
| `organic_results[].offers[].description` | Details of active promotional discounts, including Clubcard pricing. |
| `organic_results[].rating` | Average customer rating score out of 5. |
| `organic_results[].reviews` | Total count of submitted customer reviews. |
| `filters[].options[].id` | Filter identifier string used to narrow search results via the facet parameter. |
| `search_information.total_results` | Total number of products matching the query. |

### Notes

- The `tesco_domain` parameter sets the regional catalog, language, and currency, defaulting to `tesco.com`.
- Multiple filter values from `filters[].options[].id` can be joined using `||` inside the `facet` parameter.
- Result sets paginate through the `page` parameter, and the `num` parameter accepts either 24 or 48 items per page.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tesco/search.json`](../../../catalog/models/tesco/search.json) · Store page: https://www.sandbase.ai/model/tesco/search
