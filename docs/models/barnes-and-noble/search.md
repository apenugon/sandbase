# Barnes & Noble Product Search API: pricing, parameters and code examples

`barnes-and-noble/search` · data API · Barnes & Noble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/barnes-noble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=barnes-and-noble%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search Barnes & Noble for books, eBooks, media, and toys using keywords, titles, authors, or ISBNs. Returns item details including contributors, EANs, formats, and available category filters.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=barnes-and-noble%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=barnes-and-noble%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "barnes-and-noble/search", "q": "agatha christie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('barnes-and-noble/search', {'q': 'agatha christie'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("barnes-and-noble/search", {
  "q": "agatha christie"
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
	result, err := c.Run(ctx, "barnes-and-noble/search", sandbase.Params{
		"q": "agatha christie",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/barnes-and-noble/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the search query. You can use anything that you would use in a regular Barnes & Noble search: a title, an author, a keyword, or an ISBN (e.g., agatha christie, The Hobbit, or 9780441013593).  |
| `age` | string |  | Parameter defines the age range of the products to show (e.g., 0 - 2 Years, 6 - 8 Years, or Teens). The age ranges of a search are in filters of the JSON response. Multiple age ranges can be separated by \ \| \ \| .  |
| `color` | string |  | Parameter defines the color of the products to show (e.g., Black), for products like journals and accessories. The colors of a search are in filters of the JSON response. Multiple colors can be separated by \ \| \ \| .  |
| `price` | string |  | Parameter defines the price range of the products to show (e.g., Under $5, $10 - $15, or Over $50). The price ranges of a search are in filters of the JSON response. Multiple price ranges can be separated by \ \| \ \| .  |
| `rating` | string |  | Parameter defines the minimum average rating of the products to show, from 1 to 5 stars (e.g., 4 for products rated 4 stars and up).  |
| `sort_by` | string |  | Parameter defines the sorting order of the results. It defaults to Top Matches, the most relevant results first. Available options: bestsellers - Bestsellers newest - Newest to Oldest oldest - Oldest to Newest…  |
| `subject` | string |  | Parameter defines the subject of the products to show (e.g., Mystery & Thrillers or Science Fiction & Fantasy). The subjects of a search are in filters of the JSON response. Multiple subjects can be separated by \ \| \…  |
| `language` | string |  | Parameter defines the language of the products to show (e.g., English or Spanish). The languages of a search are in filters of the JSON response. Multiple languages can be separated by \ \| \ \| .  |
| `department` | string |  | Parameter defines the department of the products to show (e.g., Books, eBooks & NOOK, Kids' Books, or Toys & Games). The departments of a search are in filters of the JSON response. Multiple departments can be…  |
| `availability` | string |  | Parameter defines the availability of the products to show. Both options can be separated by \ \| \ \| (e.g., in_stock\ \| \ \| pre_order). Available options: in_stock - In stock, ships in 1-2 days pre_order - Pre-Order  |
| `product_format` | string |  | Parameter defines the format of the products to show (e.g., Hardcover, Paperback, eBook, Audiobook, or Vinyl LP). The formats of a search are in filters of the JSON response. Multiple formats can be separated by \ \| \…  |
| `next_page_token` | string |  | Parameter defines the next page token. It is used for retrieving the next page of results. Leave it unset for the first page. Barnes & Noble returns up to 24 results per page. The next page token can be found in the…  |

## Details

Retrieve catalog listings and search results from Barnes & Noble using a search query, ISBN, author, or title. Results contain item metadata such as titles, contributors, identifiers, series details, and release dates. Optional parameters filter results by format, department, availability, rating, and sort order.

### Use cases

- Looking up book metadata, contributor roles, and EAN identifiers for inventory cataloging.
- Tracking bestselling titles and sales ranks across specific departments and genres.
- Monitoring product availability and format variations such as paperback, hardcover, or eBook.
- Verifying series names and volume numbers for catalog curation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/barnes-and-noble/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "agatha christie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the search query. You can use anything that you would use in a regular Barnes & Noble search: a title, an author, a keyword, or an ISBN (e.g., agatha christie, The Hobbit, or 9780441013593). |
| `sort_by` | string | No | Parameter defines the sorting order of the results. It defaults to Top Matches, the most relevant results first. Available options: bestsellers - Bestsellers newest - Newest to Oldest oldest - Oldest to Newest price_low_to_high - Price: Low to High price_high_to_low - Price: High to Low title - Title: A to Z |
| `availability` | string | No | Parameter defines the availability of the products to show. Both options can be separated by \ / \ / (e.g., in_stock\ / \ / pre_order). Available options: in_stock - In stock, ships in 1-2 days pre_order - Pre-Order |
| `department` | string | No | Parameter defines the department of the products to show (e.g., Books, eBooks & NOOK, Kids' Books, or Toys & Games). The departments of a search are in filters of the JSON response. Multiple departments can be separated by \ / \ / . |
| `subject` | string | No | Parameter defines the subject of the products to show (e.g., Mystery & Thrillers or Science Fiction & Fantasy). The subjects of a search are in filters of the JSON response. Multiple subjects can be separated by \ / \ / . |
| `product_format` | string | No | Parameter defines the format of the products to show (e.g., Hardcover, Paperback, eBook, Audiobook, or Vinyl LP). The formats of a search are in filters of the JSON response. Multiple formats can be separated by \ / \ / (e.g., Hardcover\ / \ / Paperback). |
| `age` | string | No | Parameter defines the age range of the products to show (e.g., 0 - 2 Years, 6 - 8 Years, or Teens). The age ranges of a search are in filters of the JSON response. Multiple age ranges can be separated by \ / \ / . |
| `price` | string | No | Parameter defines the price range of the products to show (e.g., Under $5, $10 - $15, or Over $50). The price ranges of a search are in filters of the JSON response. Multiple price ranges can be separated by \ / \ / . |
| `rating` | string | No | Parameter defines the minimum average rating of the products to show, from 1 to 5 stars (e.g., 4 for products rated 4 stars and up). |
| `language` | string | No | Parameter defines the language of the products to show (e.g., English or Spanish). The languages of a search are in filters of the JSON response. Multiple languages can be separated by \ / \ / . |
| `color` | string | No | Parameter defines the color of the products to show (e.g., Black), for products like journals and accessories. The colors of a search are in filters of the JSON response. Multiple colors can be separated by \ / \ / . |
| `next_page_token` | string | No | Parameter defines the next page token. It is used for retrieving the next page of results. Leave it unset for the first page. Barnes & Noble returns up to 24 results per page. The next page token can be found in the SerpApi JSON response: serpapi_pagination -> next_page_token. It must be used with the same search parameters as the search it comes from. **The token expires 15 minutes after the search it comes from. Expired tokens still work up to page 5, more slowly, as Barnes & Noble's pages are loaded again from the first one. For later pages, redo the search from its first page with no_cache set to true.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": [
    {
      "options": [
        {
          "count": 5688,
          "serpapi_link": "https://serpapi.com/search.json?availability=in_stock&engine=barnes_and_noble&q=agatha+christie",
          "text": "In stock, ships in 1-2 days",
          "value": "in_stock"
        }
      ],
      "parameter": "availability",
      "title": "Availability"
    }
  ],
  "organic_results": [
    {
      "contributors": [
        {
          "link": "https://www.barnesandnoble.com/authors/agatha-christie?contributorId=170686",
          "name": "Agatha Christie",
          "role": "Author"
        }
      ],
      "description": "“This is Agatha Christie’s masterpiece, and if she never wrote another word, she’d have still gone down as the Queen.” –LOUISE PENNY, #1 New York Times bests...",
      "ean": "9780063221086",
      "format": "Paperback",
      "link": "https://www.barnesandnoble.com/w/the-murder-of-roger-ackroyd-agatha-christie/1013985735?ean=9780063221086",
      "position": 1,
      "price": 10.99,
      "publication_time_iso8601": "2021-12-28T05:00:00Z",
      "sales_rank": 2711,
      "series": "Hercule Poirot Series",
      "series_number": 4,
      "thumbnail": "https://cdn.shopify.com/s/files/1/0674/5433/7265/files/9780063221086_p0.jpg?v=1766600366",
      "title": "The Murder of Roger Ackroyd (Hercule Poirot Series)",
      "work_id": "1013985735"
    }
  ],
  "search_information": {
    "query_displayed": "agatha christie",
    "total_results": 5800
  },
  "search_metadata": {
    "barnes_and_noble_url": "https://www.barnesandnoble.com/search?q=agatha+christie",
    "created_at": "2026-12-27 18:33:52 UTC",
    "id": "6b315a10136b1a2ea1508717",
    "json_endpoint": "https://serpapi.com/searches/QeEgyKP6jbmeZOmtVqGVZL1_8jPfeJwtoTRhVdQcZGU/6b315a10136b1a2ea1508717.json",
    "markdown_endpoint": "https://serpapi.com/searches/QeEgyKP6jbmeZOmtVqGVZL1_8jPfeJwtoTRhVdQcZGU/6b315a10136b1a2ea1508717.md",
    "prettify_html_file": "https://serpapi.com/searches/QeEgyKP6jbmeZOmtVqGVZL1_8jPfeJwtoTRhVdQcZGU/6b315a10136b1a2ea1508717.prettify",
    "processed_at": "2026-12-27 18:33:52 UTC",
    "raw_html_file": "https://serpapi.com/searches/QeEgyKP6jbmeZOmtVqGVZL1_8jPfeJwtoTRhVdQcZGU/6b315a10136b1a2ea1508717.html",
    "status": "Success",
    "total_time_taken": 0.51
  },
  "search_parameters": {
    "engine": "barnes_and_noble",
    "q": "agatha christie"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=barnes_and_noble&next_page_token=1U5hTHicNZDNbpwwFIXVvk6VCMMwClKzKAPMQMamHn6MvYkYQ8D8FAokgNd9lCZd93HapymV2t29R-dcfed--...",
    "next_page_token": "1U5hTHicNZDNbpwwFIXVvk6VCMMwClKzKAPMQMamHn6MvYkYQ8D8FAokgNd9lCZd93HapymV2t29R-dcfed--96nRf7-tR-67un3u4_56qks8WRKjGe36pbzwZMsQf93waq4YlZTQoknGNoaWhWFtlg9E6dEF..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `filters[].parameter` | The query parameter name associated with the filter category. |
| `organic_results[].title` | The title of the product or book listing. |
| `organic_results[].ean` | The standard European Article Number or ISBN-13 identifier for the item. |
| `organic_results[].contributors[].name` | The full name of an author, editor, or other contributor. |
| `organic_results[].format` | The physical or digital format of the product, such as paperback or hardcover. |
| `organic_results[].sales_rank` | The numerical sales ranking of the product on the site. |
| `organic_results[].series` | The name of the series the item belongs to. |
| `serpapi_pagination.next_page_token` | The pagination token required to fetch the next page of search results. |

### Notes

- Each page returns up to 24 results.
- Next page tokens expire 15 minutes after the query that generated them.
- Multiple filter values for parameters such as department, subject, and product format can be joined using two pipe characters (||).

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/barnes-and-noble/search.json`](../../../catalog/models/barnes-and-noble/search.json) · Store page: https://www.sandbase.ai/model/barnes-and-noble/search
