# eBay Item Reviews API: pricing, parameters and code examples

`ebay/reviews` · data API · eBay · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ebay.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ebay%2Freviews#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve buyer feedback and review entries for specific eBay listings using a seller username and numeric item identifier.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ebay%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ebay/reviews", "seller": "musicmagpie", "item_id": "388071794887"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ebay/reviews', {'seller': 'musicmagpie', 'item_id': '388071794887'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ebay/reviews", {
  "seller": "musicmagpie",
  "item_id": "388071794887"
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
	result, err := c.Run(ctx, "ebay/reviews", sandbase.Params{
		"seller": "musicmagpie",
		"item_id": "388071794887",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ebay/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Compatibility alias for item_id accepting the numeric eBay item identifier in reviews actions. Does not serve as a free-text search query; use keyword for product searches.  |
| `url` | string |  | Overrides automatic URL construction with a direct eBay store/seller listing page in store actions, or a /fdbk/ feedback page in reviews actions. Providing a URL does not waive the requirement for seller or item_id…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `domain` | string |  | Selects the eBay site domain, such as ebay.com, ebay.de, or ebay.co.uk, without a scheme or path. It defaults to ebay.com and is used to build pages for search, store, and reviews. Supported sites: ebay.com,…  |
| `seller` | string | yes | The exact eBay seller account username, not a store display title or company name. Used in store queries to fetch seller item listings, and in reviews queries paired with item_id to retrieve buyer feedback.  |
| `country` | string |  | A compatibility input for domain that also takes an eBay site domain such as ebay.com, not a country code such as US or DE. When both are present, domain takes precedence.  |
| `item_id` | string | yes | The numeric eBay item identifier associated with a seller listing (typically extracted from /itm/ URLs), used paired with seller in reviews queries. Represents a specific listing, not a generalized catalog product ID…  |
| `username` | string |  | Compatibility alias for the seller account username in store and reviews actions. The seller parameter takes precedence and remains required; this field does not represent buyer or reviewer handles.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `product_id` | string |  | Compatibility alias for item_id accepting the numeric eBay item identifier. reviews actions still require item_id.  |
| `seller_name` | string |  | The eBay seller account username.  |

## Details

This endpoint returns customer reviews and transaction feedback for items listed on eBay. Queries require both the seller account username and the item listing ID. Each record includes review text, buyer ratings, relative submission times, and product pricing details.

### Use cases

- Analyze customer sentiment and satisfaction trends on specific eBay listings.
- Monitor buyer feedback for competitor listings across international eBay domains.
- Extract item feedback history to identify recurring quality or delivery issues.
- Aggregate buyer feedback text and ratings into merchant analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ebay/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller": "musicmagpie", "item_id": "388071794887"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller` | string | Yes | The exact eBay seller account username, not a store display title or company name. Used in store queries to fetch seller item listings, and in reviews queries paired with item_id to retrieve buyer feedback. |
| `item_id` | string | Yes | The numeric eBay item identifier associated with a seller listing (typically extracted from /itm/ URLs), used paired with seller in reviews queries. Represents a specific listing, not a generalized catalog product ID or review entry ID. |
| `country` | string | No | A compatibility input for domain that also takes an eBay site domain such as ebay.com, not a country code such as US or DE. When both are present, domain takes precedence. |
| `domain` | string | No | Selects the eBay site domain, such as ebay.com, ebay.de, or ebay.co.uk, without a scheme or path. It defaults to ebay.com and is used to build pages for search, store, and reviews. Supported sites: ebay.com, ebay.co.uk, ebay.de, ebay.com.au, ebay.ca, ebay.fr, ebay.it, ebay.es, ebay.nl, ebay.at, ebay.ch, ebay.ie, ebay.pl. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `product_id` | string | No | Compatibility alias for item_id accepting the numeric eBay item identifier. reviews actions still require item_id. |
| `q` | string | No | Compatibility alias for item_id accepting the numeric eBay item identifier in reviews actions. Does not serve as a free-text search query; use keyword for product searches. |
| `seller_name` | string | No | The eBay seller account username. |
| `url` | string | No | Overrides automatic URL construction with a direct eBay store/seller listing page in store actions, or a /fdbk/ feedback page in reviews actions. Providing a URL does not waive the requirement for seller or item_id parameters. |
| `username` | string | No | Compatibility alias for the seller account username in store and reviews actions. The seller parameter takes precedence and remains required; this field does not represent buyer or reviewer handles. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 20,
  "next_page_token": "pt1.e4rjk8EM-l1q1IsSTgHgIfeR1vt4qGvIAeY-5dt881iWH4ex6rW85_vqNzxctGBNjkcrFP2ar20EXTqLuLcWU4NRdf8HsRF-k0kv1fVMydLEETX6hoX_D4-8IREH2V6gI9ouIWefgywvLcH6TRBk9NWtL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ebay",
  "results": [
    {
      "currency": "GBP",
      "image_count": 0,
      "platform": "ebay",
      "product_id": 388071794887,
      "product_name": "The Bikeriders DVD (2025) Austin Butler, Nichols (DIR) cert 15 ***NEW*** (#",
      "product_price": "GBP 8.50",
      "product_price_value": 8.5,
      "rating": "POSITIVE",
      "rating_scale": 5,
      "submitted_at": "Past month",
      "text": "Order delivered on time with no issues",
      "username": "eBay automated feedback"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].product_id` | The numeric identifier of the reviewed eBay listing. |
| `results[].product_name` | The title of the listing associated with the feedback. |
| `results[].rating` | The overall rating or sentiment classification left by the buyer. |
| `results[].text` | The feedback comment or review text submitted by the buyer. |
| `results[].submitted_at` | A relative timestamp indicating when the feedback was posted. |
| `results[].username` | The username of the reviewer or an indicator for automated feedback. |
| `results[].product_price_value` | The numeric price of the item at the time of the transaction. |
| `next_page_token` | A token passed to page_token to retrieve the next page of results. |

### Notes

- Both seller and item_id are required to retrieve feedback entries.
- Pagination is handled by passing next_page_token into page_token on subsequent calls.
- The limit parameter accepts values from 1 to 100, with a default of 20 rows.
- Target specific international sites, such as ebay.co.uk or ebay.de, using the domain parameter.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ebay/reviews.json`](../../../catalog/models/ebay/reviews.json) · Store page: https://www.sandbase.ai/model/ebay/reviews
