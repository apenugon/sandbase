# SHEIN Product Search by Keyword API: pricing, parameters and code examples

`shein/search` · data API · SHEIN · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shein.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shein%2Fsearch#inspect)

**Price:** variable (reference: $0.0048) · **Modes:** sync

Search the SHEIN US catalog by keyword to retrieve product listings with prices, stock status, ratings, and image links.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0048**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shein%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shein%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shein/search", "query": "summer dress"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shein/search', {'query': 'summer dress'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shein/search", {
  "query": "summer dress"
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
	result, err := c.Run(ctx, "shein/search", sandbase.Params{
		"query": "summer dress",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shein/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | 1-based results page of up to 100 products. An empty page means the list has ended. Each page is billed as one request. default `1`; range 1– |
| `query` | string | yes | Search keywords, e.g. "summer dress".  |

## Details

This API retrieves search results from the SHEIN US store for any search term. Responses include product IDs, titles, brands, current and original prices, ratings, review counts, and image galleries. Requests require a query string and accept an optional page number for pagination.

### Use cases

- Track price reductions by comparing current and original prices across product listings.
- Monitor stock availability for apparel items under specific search terms.
- Benchmark customer sentiment by collecting ratings and review counts across competing brands.
- Collect product image galleries and category classifications for catalog research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shein/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "summer dress"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search keywords, e.g. "summer dress". |
| `page` | integer | No | 1-based results page of up to 100 products. An empty page means the list has ended. Each page is billed as one request. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "hasMore": true,
    "items": [
      {
        "brand": "Aloruh",
        "category": "Women Mini Dresses",
        "currency": "USD",
        "image": "https://img.ltwebstatic.com/v4/j/pi/2026/07/29/74/1785289984e4e049d57902907b109afc6ded082fae_thumbnail_405x552.jpg",
        "images": [
          "https://img.ltwebstatic.com/v4/j/pi/2026/07/29/de/1785289988b521431e5befb08ee7dc9d35a8489aa6_thumbnail_405x552.jpg"
        ],
        "inStock": true,
        "originalPrice": 17.79,
        "price": 15.21,
        "productId": "532398496",
        "rating": 4.65,
        "reviewsCount": 1001,
        "title": "Aloruh Women's Solid Color One Shoulder Mini Dress Tropical",
        "url": "https://us.shein.com/Aloruh-Women-s-Solid-Color-One-Shoulder-Mini-Dress-Tropical-p-532398496.html"
      }
    ],
    "totalResults": 19563
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.hasMore` | Indicates whether additional pages of search results are available. |
| `data.totalResults` | Total count of products matching the search query. |
| `data.items[].productId` | Unique numeric identifier for the product listing. |
| `data.items[].title` | Full display title of the product. |
| `data.items[].brand` | Brand name associated with the product. |
| `data.items[].price` | Current listing price of the item. |
| `data.items[].originalPrice` | Original price of the item before any discounts. |
| `data.items[].inStock` | Boolean flag indicating whether the item is available in stock. |
| `data.items[].rating` | Average user rating score for the item. |
| `data.items[].images[]` | URL link to a product image in the gallery. |

### Notes

- The page parameter starts at 1 and returns up to 100 products per request.
- An empty items list indicates that all available search results have been retrieved.
- Check data.hasMore to determine if further pages exist for the current query.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0048 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shein/search.json`](../../../catalog/models/shein/search.json) · Store page: https://www.sandbase.ai/model/shein/search
