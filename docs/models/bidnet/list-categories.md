# BidNet List Categories API: pricing, parameters and code examples

`bidnet/list-categories` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bidnet-direct.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bidnet%2Flist-categories#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Look up a sector's `category_id` or compare open-bid volume across sectors.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bidnet%2Flist-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bidnet%2Flist-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/list-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/list-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bidnet/list-categories", {});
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
	result, err := c.Run(ctx, "bidnet/list-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bidnet/list-categories` with the body above minus `model`.

## Details

Returns the complete list of NAICS-sector procurement categories from BidNet Direct along with the live count of open solicitations in each. It requires no request parameters or body. The returned category identifiers can be used to filter queries in search endpoints.

### Use cases

- Retrieve valid category identifiers to filter results in bidnet/search-solicitations.
- Compare open solicitation volume across different industry sectors.
- Populate category dropdowns or sector filters in procurement dashboards.
- Monitor shifts in active bid counts across major NAICS procurement sectors over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "id": "321989",
      "listing_url": "https://www.bidnetdirect.com/public/solicitations/accommodation-and-food-services-321989",
      "name": "Accommodation and Food Services",
      "open_count": 270,
      "slug": "accommodation-and-food-services",
      "slug_id": "accommodation-and-food-services-321989"
    }
  ],
  "count": 20,
  "observed_at_ms": 1797168772382,
  "source_url": "https://www.bidnetdirect.com/public/solicitations/categories/byCategories"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories[]` | List of industry sector categories currently tracking solicitations. |
| `categories[].id` | Unique numeric category identifier as a string, used for filtering searches. |
| `categories[].name` | Display name of the category or industry sector. |
| `categories[].open_count` | Total number of open, active solicitations currently listed in this category. |
| `categories[].slug` | URL-friendly string representation of the category name. |
| `categories[].slug_id` | Hyphenated combination of the category slug and numeric ID used in BidNet URLs. |
| `categories[].listing_url` | BidNet public web page URL displaying bids filed under this category. |
| `count` | Total number of category entries returned in the categories array. |
| `observed_at_ms` | Timestamp when category counts were recorded, in milliseconds since the Unix epoch. |

### Notes

- This endpoint takes an empty JSON object `{}` and does not accept any query parameters.
- Use the returned `categories[].id` values to restrict queries in [bidnet/search-solicitations](/apis/bidnet/search-solicitations).
- All available categories are returned in a single array without pagination.
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-categories.json`](../../../catalog/models/bidnet/list-categories.json) · Store page: https://www.sandbase.ai/model/bidnet/list-categories
