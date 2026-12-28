# eBay Store Listings API: pricing, parameters and code examples

`ebay/store` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Fstore#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List product listings from a specific eBay seller using their account username. Filter results by localized eBay domains and navigate through catalog pages.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fstore#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Fstore#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/store", "seller": "musicmagpie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/store', {'seller': 'musicmagpie'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/store", {
  "seller": "musicmagpie"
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
	result, err := c.Run(ctx, "ebay/store", sandbase.Params{
		"seller": "musicmagpie",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/store` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Overrides automatic URL construction with a direct eBay store/seller listing page in store actions, or a /fdbk/ feedback page in reviews actions. Providing a URL does not waive the requirement for seller or item_id…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `store` | string |  | Compatibility alias for seller representing the seller account username, not an arbitrary shop title. The store action still requires the primary seller parameter.  |
| `domain` | string |  | Selects the eBay site domain, such as ebay.com, ebay.de, or ebay.co.uk, without a scheme or path. It defaults to ebay.com and is used to build pages for search, store, and reviews. Supported sites: ebay.com,…  |
| `seller` | string | yes | The exact eBay seller account username, not a store display title or company name. Used in store queries to fetch seller item listings, and in reviews queries paired with item_id to retrieve buyer feedback.  |
| `country` | string |  | A compatibility input for domain that also takes an eBay site domain such as ebay.com, not a country code such as US or DE. When both are present, domain takes precedence.  |
| `username` | string |  | Compatibility alias for the seller account username in store and reviews actions. The seller parameter takes precedence and remains required; this field does not represent buyer or reviewer handles.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API retrieves active item listings associated with an eBay seller account. It requires the exact seller username and supports domain selection for localized eBay marketplaces like ebay.co.uk or ebay.de. The output provides listing titles, item identifiers, pricing, item condition, and product URLs.

### Use cases

- Monitor competitor inventory and pricing trends across specific seller accounts.
- Audit active merchant listings for stock availability and condition data.
- Aggregate regional product offerings from localized eBay marketplaces.
- Extract item IDs and listing URLs for cross-platform catalog matching.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/store" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller": "musicmagpie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller` | string | Yes | The exact eBay seller account username, not a store display title or company name. Used in store queries to fetch seller item listings, and in reviews queries paired with item_id to retrieve buyer feedback. |
| `country` | string | No | A compatibility input for domain that also takes an eBay site domain such as ebay.com, not a country code such as US or DE. When both are present, domain takes precedence. |
| `domain` | string | No | Selects the eBay site domain, such as ebay.com, ebay.de, or ebay.co.uk, without a scheme or path. It defaults to ebay.com and is used to build pages for search, store, and reviews. Supported sites: ebay.com, ebay.co.uk, ebay.de, ebay.com.au, ebay.ca, ebay.fr, ebay.it, ebay.es, ebay.nl, ebay.at, ebay.ch, ebay.ie, ebay.pl. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `store` | string | No | Compatibility alias for seller representing the seller account username, not an arbitrary shop title. The store action still requires the primary seller parameter. |
| `url` | string | No | Overrides automatic URL construction with a direct eBay store/seller listing page in store actions, or a /fdbk/ feedback page in reviews actions. Providing a URL does not waive the requirement for seller or item_id parameters. |
| `username` | string | No | Compatibility alias for the seller account username in store and reviews actions. The seller parameter takes precedence and remains required; this field does not represent buyer or reviewer handles. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "store",
  "count": 20,
  "next_page_token": "pt1.AbNEhW4taVlWm6IvabkMMIi-Zu6jPWXQPNeeLb7svj2KGjHhC4gfySAWMsUvsjxvree20EgDei14vq_7sxjGkisPaIA8XURRphmH-lF3XzTw8svFCOmLcCBoTEeMdI-c-XIgXwBgqz7PMSSDVGXeNRYX5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ebay",
  "results": [
    {
      "condition": "Pre-Owned",
      "currency": "USD",
      "image_url": "https://i.ebayimg.com/images/g/NQYAAeSw88dp~d8j/s-l500.webp",
      "item_id": "306926170050",
      "platform": "ebay",
      "price": 7.78,
      "price_text": "$7.78",
      "scraped_at": "2026-12-27T14:49:33.443000+00:00",
      "seller": "musicmagpie",
      "shipping": "+$4.46 delivery",
      "title": "The Smiths: The Very Best of the Smiths",
      "url": "https://www.ebay.com/itm/306926170050"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string needed to retrieve the subsequent page of listings. |
| `pagination.has_more` | Indicates whether additional listing pages remain. |
| `results[].item_id` | Unique numeric identifier for the eBay listing. |
| `results[].title` | Product title as shown on the listing. |
| `results[].price` | Numeric item price. |
| `results[].currency` | Three-letter currency code for the item price. |
| `results[].condition` | Item state, such as Brand New or Pre-Owned. |
| `results[].shipping` | Postage or delivery cost text displayed for the item. |
| `results[].url` | Direct web address to the listing page. |

### Notes

- Provide the exact seller account username rather than a store name or company display title.
- Pagination tokens remain valid for 24 hours; pass the received next_page_token into page_token to fetch subsequent pages.
- The limit parameter accepts values from 1 to 50, with a default of 20 results per request.
- Attributes such as seller, condition, and shipping may be missing from certain items if eBay omits them from search views.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/store.json`](../../../catalog/models/ebay/store.json) · Store page: https://www.sandbase.ai/model/ebay/store
