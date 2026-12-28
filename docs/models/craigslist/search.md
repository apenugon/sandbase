# Craigslist Classifieds Search API: pricing, parameters and code examples

`craigslist/search` · data API · Craigslist · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/craigslist.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=craigslist%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Craigslist classified ads by keyword, category, and regional city subdomain. Retrieve matching listings with prices, geographic coordinates, post timestamps, and item details.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "craigslist/search", "keyword": "bicycle"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('craigslist/search', {'keyword': 'bicycle'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("craigslist/search", {
  "keyword": "bicycle"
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
	result, err := c.Run(ctx, "craigslist/search", sandbase.Params{
		"keyword": "bicycle",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/craigslist/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts results by post date (newest), ascending price (price_asc), or relevance (relevance), defaulting to post date if omitted. Does not sort by seller reputation or transaction volume.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `region` | string |  | The city site, such as newyork, sfbay or london; every city listed by craigslist.areas is accepted, as are aliases such as nyc, la, dc and sanfrancisco. Without it the search runs on newyork. A city that is not in that…  |
| `country` | string |  | Selects the target city subdomain rather than a country code. Accepts values listed in the schema, such as newyork, sfbay, or toronto. When provided, overrides subdomain selections made by region or location.  |
| `keyword` | string | yes | For search, the search term for Craigslist classifieds, such as bicycle; the resulting listings depend on the selected category, so the same term can query sales, housing, or jobs. For search_suggest, what someone has…  |
| `category` | string |  | Specifies the listing category slug: for_sale (default), cars_trucks, electronics, furniture, housing_apartments_houses, housing_rooms_shares, housing_sublets_temporary, jobs, gigs, resumes, services, community, or…  |
| `location` | string |  | Acts as a fallback input for region, evaluated only when region is omitted. Maps to a Craigslist city subdomain, not street addresses, zip codes, or geographic coordinates.  |
| `max_price` | string |  | Sets the maximum listing price for the selected city subdomain and category. Used alongside min_price, with currency and billing cycles determined by individual listings. Filtering uses whole numbers: decimals round up…  |
| `min_price` | string |  | Sets the minimum listing price for the selected city subdomain and category. Does not represent API request costs, and price meanings vary across categories (such as resale items versus housing rent). Filtering uses…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns classified listings matching specified search terms and filters across global Craigslist city sites. You supply a search keyword along with optional parameters such as category slugs, target city subdomains, price boundaries, and sort orders. Each response returns structured listing data alongside cursor tokens for retrieving subsequent result pages.

### Use cases

- Track second-hand electronics and bicycle listings across specific metropolitan areas.
- Monitor rental apartment availability within defined price ranges in target city subdomains.
- Gather local job and gig listings matching specific skill keywords for workforce research.
- Analyze used car and truck listing prices across multiple regional boards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/craigslist/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "bicycle"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | For search, the search term for Craigslist classifieds, such as bicycle; the resulting listings depend on the selected category, so the same term can query sales, housing, or jobs. For search_suggest, what someone has typed into the search box so far, such as bik, up to 200 characters. |
| `category` | string | No | Specifies the listing category slug: for_sale (default), cars_trucks, electronics, furniture, housing_apartments_houses, housing_rooms_shares, housing_sublets_temporary, jobs, gigs, resumes, services, community, or events. |
| `country` | string | No | Selects the target city subdomain rather than a country code. Accepts values listed in the schema, such as newyork, sfbay, or toronto. When provided, overrides subdomain selections made by region or location. |
| `location` | string | No | Acts as a fallback input for region, evaluated only when region is omitted. Maps to a Craigslist city subdomain, not street addresses, zip codes, or geographic coordinates. |
| `max_price` | string | No | Sets the maximum listing price for the selected city subdomain and category. Used alongside min_price, with currency and billing cycles determined by individual listings. Filtering uses whole numbers: decimals round up (145.98 becomes 146). |
| `min_price` | string | No | Sets the minimum listing price for the selected city subdomain and category. Does not represent API request costs, and price meanings vary across categories (such as resale items versus housing rent). Filtering uses whole numbers: decimals round down (39.81 becomes 39). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `region` | string | No | The city site, such as newyork, sfbay or london; every city listed by craigslist.areas is accepted, as are aliases such as nyc, la, dc and sanfrancisco. Without it the search runs on newyork. A city that is not in that list is rejected with a 422. Supported countries: US, CA, GB, AU, NZ, IE, AE, AR, AT, BD, BE, BG, BO, BR, CH, CL, CN, CO, CR, CZ, DE, DK, DO, EC, EG, ES, ET, FI, FR, GH, GR, GT, GU, HK, HR, HU, ID, IL, IN, IQ, IR, IS, IT, JP, KE, KR, KW, LB, LU, MA, MX, MY, NI, NL, NO, PA, PE, PH, PK, PL, PR, PS, PT, RO, RU, SE, SG, SV, TH, TN, TR, TW, UA, UY, VE, VI, VN, ZA. |
| `sort` | string | No | Sorts results by post date (newest), ascending price (price_asc), or relevance (relevance), defaulting to post date if omitted. Does not sort by seller reputation or transaction volume. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.i61wAzbQC6LvTURVDAQbjA8FN6aJc-Na6CN9NViSl5yvrlY2Vg3KdnUxNt6_qVzKfLaONKNKov6nhGG18PeBdLi0XqjCfecviZzkpOUWVkm-G0b5BPsMosxVH9TdgcJ485iwyk_m6OUkXjUpQGIg0RQDy...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "craigslist",
  "results": [
    {
      "category": "For Sale",
      "currency": "USD",
      "id": "8008973586",
      "lat": 40.6336,
      "lng": -73.996,
      "location": "bklyn  1ST FLR 24  sales props rentals",
      "platform": "craigslist",
      "posted_at": "2026-12-01T02:22:24-05:00",
      "price": 245,
      "text": "mirrors galore shadow MIRRORS pier, beveled *P - $150 (bklyn props  sales) mirors $10- $500 for the winged edge\nheavy beautiful piece about 60 wide and 50 hi...",
      "title": "shadow mirrors beveled rectangle round vintage, mod too many sizes",
      "url": "https://www.craigslist.org/view/d/brooklyn-shadow-mirrors-beveled/mFWt2Gp3TktwPmBdPztF6d"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of listings returned in the current response page. |
| `next_page_token` | Cursor string passed into subsequent requests to fetch the next page of results. |
| `pagination.has_more` | Boolean indicator showing if additional listings remain beyond the current page. |
| `results[].id` | Unique identifier assigned to the classified listing. |
| `results[].title` | Headline of the classified post. |
| `results[].price` | Numerical price specified on the listing. |
| `results[].currency` | Three-letter currency code corresponding to the listing price. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the post appeared. |
| `results[].location` | Text description of the neighborhood or local area provided by the poster. |
| `results[].url` | Web address linking directly to the listing on Craigslist. |

### Notes

- City targets accept Craigslist subdomain handles or aliases such as newyork, nyc, sfbay, or toronto rather than street addresses or postal codes.
- Price filtering uses whole integers: min_price rounds decimals down, while max_price rounds decimals up.
- Page tokens remain valid for 24 hours and must be passed into page_token with all other query parameters unchanged.
- Listings may omit phone numbers and email addresses, and categories can occasionally appear as abbreviated codes.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/craigslist/search.json`](../../../catalog/models/craigslist/search.json) · Store page: https://www.sandbase.ai/model/craigslist/search
