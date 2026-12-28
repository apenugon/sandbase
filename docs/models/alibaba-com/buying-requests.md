# Alibaba.com Buying Requests (RFQ) API: pricing, parameters and code examples

`alibaba-com/buying-requests` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fbuying-requests#inspect)

**Price:** $0.036 per run in this example (actual price may vary) · **Modes:** sync

List buyer requests for quotation (RFQs) from Alibaba.com filtered by keyword, country, category, and date.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.036 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fbuying-requests#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fbuying-requests#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/buying-requests"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/buying-requests', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/buying-requests", {});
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
	result, err := c.Run(ctx, "alibaba-com/buying-requests", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/buying-requests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of results: relevance (default) on every list that sorts; popular (sales in the last 180 days, highest first) on search and category_products; newest (latest posted first) on buying_requests.  |
| `keyword` | string |  | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search…  |
| `language` | string |  | Keep requests written in this language: en, es, pt, fr, ru, it, de, ja or ko.  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |
| `category_id` | string |  | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on…  |
| `quantity_max` | integer |  | Keep requests for at most this quantity.  |
| `quantity_min` | integer |  | Keep requests for at least this quantity.  |
| `posted_within` | string |  | Keep requests posted within this time: 1h, 3h, 12h, 24h, 3d or 7d.  |
| `has_attachments` | string |  | Pass true to keep only requests with attached files.  |
| `buyer_country_code` | string |  | Keep requests from buyers in this country, as a two-letter code such as US. A few codes are not recognized by the platform, which then returns all countries. Any two-letter ISO 3166-1 country code is accepted.  |

## Details

This endpoint returns requests for quotation (RFQs) posted by buyers on Alibaba.com, delivering 20 records per page. You can filter entries by keyword, top-level category ID, buyer country code, quantity thresholds, or time window. Each entry includes product specifications, required quantities, buyer country data, and a link to the full request.

### Use cases

- Track new buyer demand for specific industrial parts and consumer goods.
- Monitor sourcing inquiries originating from designated target countries.
- Identify high-volume procurement requests that still have open quote slots.
- Extract RFQ URLs to query full specification details on companion endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/buying-requests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `buyer_country_code` | string | No | Keep requests from buyers in this country, as a two-letter code such as US. A few codes are not recognized by the platform, which then returns all countries. Any two-letter ISO 3166-1 country code is accepted. |
| `category_id` | string | No | A category ID, a digit string. On category_products and image_search, any category, such as the category_id on product rows. On top_suppliers, a leaf category (is_leaf on categories, or shop_rank_category_id on product_detail). On categories, the parent whose children you want (leave it out for top-level categories). On customizable_products and buying_requests, a top-level category, such as 36 or 39. |
| `has_attachments` | string | No | Pass true to keep only requests with attached files. |
| `keyword` | string | No | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search one store on shop_products, and an optional filter on buying_requests. |
| `language` | string | No | Keep requests written in this language: en, es, pt, fr, ru, it, de, ja or ko. |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |
| `posted_within` | string | No | Keep requests posted within this time: 1h, 3h, 12h, 24h, 3d or 7d. |
| `quantity_max` | integer | No | Keep requests for at most this quantity. |
| `quantity_min` | integer | No | Keep requests for at least this quantity. |
| `sort` | string | No | Order of results: relevance (default) on every list that sorts; popular (sales in the last 180 days, highest first) on search and category_products; newest (latest posted first) on buying_requests. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "buying_requests",
  "count": 20,
  "next_page_token": "pt1.mmrnBpn4okpFqjDVCJFzA9tDR6On_VM9NbcQdiTEHGzWV6luUaaeMuglYsI6_yP3eYki_XsTBzfomD8T7ytgSOV4Ed8pA0ZIjDf-548Avs52YGLx5bkc710UZyM7fikMrvyvEiXFio5M6WGnEMp2ZRvCl...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "buyer_country_code": "IN",
      "buyer_country_name": "India",
      "collected_at": "2026-12-27T09:02:22+00:00",
      "description": "Please provide a quote for the following:Art Markers Product specifications: Dual-side Writing:No Erasable Or Not:No",
      "has_attachments": true,
      "id": "1846497014",
      "image_url": "https://sc04.alicdn.com/kf/Sdc03380ad8d648d082d8b258da8af0d14.png",
      "is_buyer_email_verified": true,
      "platform": "alibaba_intl",
      "posted_label": "12 days ago",
      "quantity": 5000,
      "quote_left_count": 2,
      "rank": 1,
      "star_level": 3,
      "title": "Art Markers",
      "unit": "Piece/Pieces",
      "url": "https://sourcing.alibaba.com/rfq_detail.htm?p=ID1VEEyG9cguvaLM9rW4RJfog-vdR4FrRFo8NcsQ-ghlxNx70QZZftZW-G4n9oNVviT"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of buying request records returned in the current page. |
| `next_page_token` | Opaque string token passed to fetch the next page of results. |
| `results[].id` | Unique identifier of the buying request. |
| `results[].title` | Headline name of the requested item. |
| `results[].description` | Text summary containing buyer requirements and product specifications. |
| `results[].buyer_country_code` | Two-letter ISO country code of the requesting buyer. |
| `results[].quantity` | Total item count or volume requested by the buyer. |
| `results[].unit` | Unit of measurement associated with the requested quantity. |
| `results[].quote_left_count` | Number of supplier quotation submissions remaining before the request closes. |
| `results[].url` | Web address for viewing the full request on Alibaba.com. |

### Notes

- Pass next_page_token into page_token to retrieve the subsequent page; the platform provides at most 250 pages.
- Each page contains up to 20 results and supports sorting by relevance or newest.
- The category_id filter requires a top-level category identifier such as 36 or 39.

### Pricing

$0.036 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/buying-requests.json`](../../../catalog/models/alibaba-com/buying-requests.json) · Store page: https://www.sandbase.ai/model/alibaba-com/buying-requests
