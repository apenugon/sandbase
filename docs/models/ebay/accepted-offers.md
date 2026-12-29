# eBay Accepted Offer Prices API: pricing, parameters and code examples

`ebay/accepted-offers` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Faccepted-offers#inspect)

**Price:** variable (reference: $0.003) · **Modes:** sync

Retrieve completed eBay sales and accepted Best Offer amounts for a search keyword.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.003**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Faccepted-offers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Faccepted-offers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/accepted-offers", "query": "Gibson Les Paul Standard 60s"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/accepted-offers', {'query': 'Gibson Les Paul Standard 60s'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/accepted-offers", {
  "query": "Gibson Les Paul Standard 60s"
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
	result, err := c.Run(ctx, "ebay/accepted-offers", sandbase.Params{
		"query": "Gibson Les Paul Standard 60s",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/accepted-offers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | 1-based results page (e.g. 2); leave it out for the first page. Use with hasMore in the output to paginate, and keep query, dates, filters, and limit the same while walking pages, because limit sets the page size.… range 1– |
| `limit` | integer |  | Maximum number of sales to return (1-240, default 240). It is also the page size when you pass page. Sales without a listing title or image are left out, so a page can hold fewer. default `240`; range 1–240 |
| `query` | string | yes | Search keyword for completed eBay sales (e.g. Gibson Les Paul Standard 60s).  |
| `endDate` | string |  | Last sale day to include, as YYYY-MM-DD (e.g. 2026-10-31).  |
| `maxPrice` | number |  | Optional maximum price paid, in USD (e.g. 2000). It trims the returned page; it does not search all history for sales at that price. range 0– |
| `minPrice` | number |  | Optional minimum price paid, in USD (e.g. 200). It trims the returned page; it does not search all history for sales at that price. range 0– |
| `condition` | string |  | Item condition filter (e.g. used). one of: `any`, `new`, `used`; default `"any"` |
| `startDate` | string |  | First sale day to include, as YYYY-MM-DD (e.g. 2026-10-01). History is available back to December 2023. With neither date set, the last 90 days are searched.  |

## Details

This endpoint returns completed eBay transactions matching a keyword search, including the final amount settled for accepted Best Offers. Results include item condition, shipping charges, listing format, and sale timestamps. Requests require a search query and accept optional date boundaries, item condition, and price filters.

### Use cases

- Track historical secondary market valuation for musical instruments or collectibles.
- Identify the discount margin sellers accept on fixed-price listings with Best Offer enabled.
- Compare final transaction amounts against active asking prices to guide resale pricing strategies.
- Audit transaction volumes and realized prices across specific historical date windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/accepted-offers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 10, "query": "Gibson Les Paul Standard 60s", "condition": "used"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search keyword for completed eBay sales (e.g. Gibson Les Paul Standard 60s). |
| `page` | integer | No | 1-based results page (e.g. 2); leave it out for the first page. Use with hasMore in the output to paginate, and keep query, dates, filters, and limit the same while walking pages, because limit sets the page size. Paging needs a limit of at least 10. |
| `limit` | integer | No | Maximum number of sales to return (1-240, default 240). It is also the page size when you pass page. Sales without a listing title or image are left out, so a page can hold fewer. |
| `endDate` | string | No | Last sale day to include, as YYYY-MM-DD (e.g. 2026-10-31). |
| `maxPrice` | number | No | Optional maximum price paid, in USD (e.g. 2000). It trims the returned page; it does not search all history for sales at that price. |
| `minPrice` | number | No | Optional minimum price paid, in USD (e.g. 200). It trims the returned page; it does not search all history for sales at that price. |
| `condition` | string | No | Item condition filter (e.g. used). |
| `startDate` | string | No | First sale day to include, as YYYY-MM-DD (e.g. 2026-10-01). History is available back to December 2023. With neither date set, the last 90 days are searched. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "hasMore": true,
    "items": [
      {
        "bestOfferAccepted": false,
        "condition": "used",
        "image": "https://i.ebayimg.com/00/s/MTA4MFg4MTA=/z/y4EAAeSwRYlrDB0X/$_1.JPG",
        "itemId": "800980914793",
        "listingType": "Fixed price",
        "shippingCost": "$0",
        "soldCurrency": "USD",
        "soldPrice": 2108.85,
        "soldUtc": 1798309140,
        "title": "Gibson Les Paul Standard 60s Unburst 2022 Flame Maple Top Guitar USA w/ Case",
        "url": "https://www.ebay.com/itm/800980914793"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.hasMore` | Indicates whether additional pages of matching sales records are available. |
| `data.items[].bestOfferAccepted` | Indicates whether the transaction completed through an accepted Best Offer negotiation. |
| `data.items[].condition` | The condition of the sold merchandise, such as new or used. |
| `data.items[].itemId` | The unique eBay listing identifier. |
| `data.items[].listingType` | The format of the original listing, such as Fixed price. |
| `data.items[].shippingCost` | The shipping cost associated with the transaction. |
| `data.items[].soldPrice` | The final item price settled at the close of the sale. |
| `data.items[].soldUtc` | The Unix epoch timestamp in seconds marking when the transaction occurred. |
| `data.items[].title` | The headline title of the eBay listing. |
| `found` | Indicates whether any matching historical sales were found for the query. |

### Notes

- Date parameters must use YYYY-MM-DD format, with searchable records extending back to December 2023.
- Omitting startDate and endDate automatically limits the search to the preceding 90 days.
- Pagination requires setting limit to at least 10 and incrementing the page parameter while hasMore remains true.
- Results sort newest first, with page capacity capped between 1 and 240 items.

### Pricing

Billed at the data source's reported cost for the call, at most $0.003 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/accepted-offers.json`](../../../catalog/models/ebay/accepted-offers.json) · Store page: https://www.sandbase.ai/model/ebay/accepted-offers
