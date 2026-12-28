# Crexi Commercial Property Search API: pricing, parameters and code examples

`crexi/search` · data API · Crexi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crexi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crexi%2Fsearch#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Crexi commercial real estate listings by location, keyword, property type, or price range. Returns property details including addresses, asking prices, asset categories, and brokerage information.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crexi%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crexi%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crexi/search", "keyword": "TX"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crexi/search', {'keyword': 'TX'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crexi/search", {
  "keyword": "TX"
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
	result, err := c.Run(ctx, "crexi/search", sandbase.Params{
		"keyword": "TX",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crexi/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts Crexi search results descending by relevance (directory match strength, default) or newest (listing date order). It does not sort by last_updated timestamp or capitalization rate, and is ignored when retrieving…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `state` | string |  | Filters by a single US state postal code, such as TX. Read only when states is omitted, and takes precedence over keyword state filtering. To query multiple states simultaneously, use the states array instead.  |
| `states` | string |  | Filters search results by US state postal codes using a string or an array of strings, such as TX or ["TX", "CA"], automatically converted to uppercase. Precedence follows states over state over keyword. Accepts state…  |
| `keyword` | string | yes | Where to search Crexi commercial real estate: a US state code (TX, CA, FL), a city with its state (Houston, TX) or a 5-digit ZIP code. Any other words search the listing text. states or state take priority when sent,…  |
| `max_price` | integer |  | Filters Crexi listings by maximum asking price in USD. Decimals round up to a whole number before the search request. Results can still include properties without a public asking price, so this parameter does not…  |
| `min_price` | integer |  | Filters listings by minimum asking price in USD. Accepts numeric values, ideally integers. This parameter does not evaluate capitalization rate or price per square foot, and is ignored by direct property_detail…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `property_types` | string |  | Filters commercial real estate by asset category using a string or array of strings, such as Office, Retail, or Multifamily. Applies strictly to search filtering rather than residential layouts, and is ignored by…  |
| `transaction_type` | string |  | Filters listings by transaction mode: sale (default) or lease, case-insensitive. Any other value, such as rent, returns 422 instead of switching to sale.  |

## Details

This endpoint returns commercial real estate listings from Crexi matching specified criteria. A keyword query representing a US state, city, ZIP code, or listing text is required. You can filter results further by asking price thresholds, property asset category, transaction mode, and specific US state postal codes.

### Use cases

- Identify retail or office assets for sale within specific US zip codes or metropolitan markets.
- Track new commercial real estate listings across regional markets.
- Filter investment properties by asking price thresholds and property asset categories.
- Extract commercial property coordinates and brokerage names for spatial mapping.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crexi/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "TX"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Where to search Crexi commercial real estate: a US state code (TX, CA, FL), a city with its state (Houston, TX) or a 5-digit ZIP code. Any other words search the listing text. states or state take priority when sent, but keyword is still required. |
| `max_price` | integer | No | Filters Crexi listings by maximum asking price in USD. Decimals round up to a whole number before the search request. Results can still include properties without a public asking price, so this parameter does not guarantee that every returned listing has a price. |
| `min_price` | integer | No | Filters listings by minimum asking price in USD. Accepts numeric values, ideally integers. This parameter does not evaluate capitalization rate or price per square foot, and is ignored by direct property_detail requests. Decimals round down. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `property_types` | string | No | Filters commercial real estate by asset category using a string or array of strings, such as Office, Retail, or Multifamily. Applies strictly to search filtering rather than residential layouts, and is ignored by direct property_detail lookup requests. |
| `sort` | string | No | Sorts Crexi search results descending by relevance (directory match strength, default) or newest (listing date order). It does not sort by last_updated timestamp or capitalization rate, and is ignored when retrieving properties directly by ID. |
| `state` | string | No | Filters by a single US state postal code, such as TX. Read only when states is omitted, and takes precedence over keyword state filtering. To query multiple states simultaneously, use the states array instead. |
| `states` | string | No | Filters search results by US state postal codes using a string or an array of strings, such as TX or ["TX", "CA"], automatically converted to uppercase. Precedence follows states over state over keyword. Accepts state codes only, not city names or country codes. |
| `transaction_type` | string | No | Filters listings by transaction mode: sale (default) or lease, case-insensitive. Any other value, such as rent, returns 422 instead of switching to sale. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.COOYcjYPtg22nvK-wM6kVRjxXWF5AuTZZLt0_3CiZv2HRdHJH6UNTasiv5926IMxspob70eY60z-R3SzPfMNK54Y-aPWfJB8L_6wUALfSY8ENmAZxAv7MpbtzPyPMALw6-Lhj8I_Jdtzc-9OSv5_RUrQM...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crexi",
  "results": [
    {
      "address": "955 S Access Rd, Clyde, TX 79510",
      "brokerage_name": "Matthews",
      "city": "Clyde",
      "id": 2701058,
      "image_url": "https://crexi.com/images/format=auto,width=716,height=444,fit=cover/assets/2701058/87b53b2ee0ad48ffb8554a20b4975d74.JPG",
      "in_opportunity_zone": false,
      "is_unpriced": false,
      "latitude": 32.4108899,
      "longitude": -99.4843603,
      "name": "69 Site New Construction RV Park with Land For Expansion",
      "platform": "crexi",
      "postal_code": "79510",
      "posted_at": "2026-09-14T13:45:12.609000+00:00",
      "price": 3400000,
      "property_types": [
        "Multifamily"
      ],
      "state": "TX",
      "status": "On-Market",
      "text": "Brand-New RV Park With Extremely Low Expenses Fueled by the Largest AI Buildout in Texas",
      "updated_at": "2026-12-15T22:09:08.557000+00:00",
      "url": "https://www.crexi.com/properties/2701058/texas-69-site-new-construction-rv-park-with-land-for-expansion"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numerical identifier for the Crexi property listing. |
| `results[].name` | Title or headline describing the property listing. |
| `results[].address` | Full street address of the commercial property. |
| `results[].price` | Listing asking price in USD. |
| `results[].property_types[]` | Commercial real estate asset categories assigned to the property. |
| `results[].brokerage_name` | Name of the brokerage firm representing the property. |
| `results[].url` | Web address for the listing on Crexi. |
| `pagination.has_more` | Indicates whether additional pages of listings remain. |
| `next_page_token` | Cursor token supplied in subsequent requests to retrieve the next page of results. |

### Notes

- The keyword parameter is required for every search even when filtering directly by state codes.
- transaction_type accepts only sale or lease; other values return an HTTP 422 error.
- Pagination tokens remain valid for 24 hours, and the final page omits next_page_token.
- The limit parameter accepts integer values from 1 to 100, with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crexi/search.json`](../../../catalog/models/crexi/search.json) · Store page: https://www.sandbase.ai/model/crexi/search
