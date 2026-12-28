# Kleinanzeigen Classified Listing Search API: pricing, parameters and code examples

`kleinanzeigen/search` · data API · Kleinanzeigen · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kleinanzeigen.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kleinanzeigen%2Fsearch#inspect)

**Price:** $0.012687 per run in this example (actual price may vary) · **Modes:** sync

Search classified advertisements on Kleinanzeigen using keywords, categories, locations, and price ranges. Returns listing details including prices, locations, seller types, and item URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012687 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012687)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kleinanzeigen%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kleinanzeigen%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kleinanzeigen/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kleinanzeigen/search', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kleinanzeigen/search", {});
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
	result, err := c.Run(ctx, "kleinanzeigen/search", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kleinanzeigen/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search words, up to 100 characters. German words find the most, such as fahrrad (bicycle) or sofa. Leave it out to list a category or place.  |
| `max_price` | integer |  | Highest price in whole euros. Together with location_id, a page can hold fewer rows.  |
| `min_price` | integer |  | Lowest price in whole euros. Together with location_id, a page can hold fewer rows.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 5 pages; each page is one call.  |
| `category_id` | string |  | Category number, such as 217 for bicycles: pick the category on kleinanzeigen.de and copy the number after the last c in the address. Leave it out for all categories.  |
| `location_id` | string |  | Place number, such as 3331 for Berlin: pick the place on kleinanzeigen.de and copy the number after the last l in the address. Leave it out for all of Germany.  |

## Details

Returns classified item listings from Kleinanzeigen with pricing, location, seller type, and item attributes. Searches accept optional query terms, category numbers, location identifiers, and price bounds. Each query returns approximately 25 standard listings plus up to 2 top ads per page.

### Use cases

- Track second-hand furniture listings and price fluctuations across specific German postal codes.
- Monitor commercial equipment inventory within targeted industrial categories.
- Identify negotiable vehicle listings within defined budget thresholds.
- Aggregate regional consumer electronics listings for local price analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kleinanzeigen/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | Category number, such as 217 for bicycles: pick the category on kleinanzeigen.de and copy the number after the last c in the address. Leave it out for all categories. |
| `keyword` | string | No | Search words, up to 100 characters. German words find the most, such as fahrrad (bicycle) or sofa. Leave it out to list a category or place. |
| `location_id` | string | No | Place number, such as 3331 for Berlin: pick the place on kleinanzeigen.de and copy the number after the last l in the address. Leave it out for all of Germany. |
| `max_price` | integer | No | Highest price in whole euros. Together with location_id, a page can hold fewer rows. |
| `min_price` | integer | No | Lowest price in whole euros. Together with location_id, a page can hold fewer rows. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 5 pages; each page is one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 27,
  "next_page_token": "pt1.TaFWbOsAnznAbt8YxrygeZTeEsfM_VWWFKfwzcnso3ynMzd0jd14mfmCkJP8U9FluboUtqWHsbynDZTkgi2ptmtTGdO4V8wiebFPdfCiABMistk0YtFyI1yE-2BOsEBpqcGQwg5j2eHGxUoKpsDHxkiCm...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kleinanzeigen",
  "results": [
    {
      "category_id": "81",
      "city": "Innenstadt-West",
      "collected_at": "2026-12-27T08:40:49+00:00",
      "currency": "EUR",
      "description": "Sonderposten Deal Welserstr. 5 59557 Lippstadt Öffnungszeiten: Mo-Fr: 10-19 Uhr, Sa 10 bis 18...",
      "image_count": 6,
      "image_url": "https://img.kleinanzeigen.de/api/v1/prod-ads/images/29/29cef3c9-22ce-4d81-a653-84d37920efc1?rule=$_59.AUTO",
      "is_negotiable": false,
      "is_shipping_available": false,
      "is_top_ad": true,
      "listing_id": "3442340922",
      "platform": "kleinanzeigen",
      "postal_code": "44139",
      "price": 298,
      "price_text": "298 €",
      "rank": 1,
      "seller_type": "pro",
      "shop_name": "Deal Sonderposten Vetriebsagentur Dortmund UG",
      "title": "Kleider-Schrank »SPAZIO« 4-trg. inkl. Spiegel weiß UVP 599,- NEU",
      "url": "https://www.kleinanzeigen.de/s-anzeige/-kleider-schrank-spazio-4-trg-inkl-spiegel-weiss-uvp-599-neu/3442340922-81-1112"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].listing_id` | Unique identifier for the classified listing. |
| `results[].title` | Headline title of the advertisement. |
| `results[].price` | Item cost in whole euros, where 0 indicates items given away for free. |
| `results[].price_text` | Raw price string as displayed by the seller, including indicators for negotiable terms. |
| `results[].is_negotiable` | Indicates whether the seller marked the listing as negotiable. |
| `results[].is_top_ad` | Indicates whether the item holds a featured top ad placement. |
| `results[].seller_type` | Category of the account, such as private or pro. |
| `results[].city` | City or neighborhood name associated with the listing. |
| `results[].posted_at` | Timestamp showing when standard listings appeared on the platform, absent for top ads. |
| `next_page_token` | Pagination token required to retrieve the subsequent page of search results. |

### Notes

- Searches allow up to 5 pages per query; supply narrower category, place, or price parameters to access deeper inventory.
- Pass next_page_token as the page_token parameter in subsequent calls while keeping all other parameters identical.
- Using location_id and price bounds together can cause a page to return fewer rows.
- Top advertisements do not provide a posted_at timestamp.

### Pricing

$0.012687 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kleinanzeigen/search.json`](../../../catalog/models/kleinanzeigen/search.json) · Store page: https://www.sandbase.ai/model/kleinanzeigen/search
