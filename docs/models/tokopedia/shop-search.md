# Tokopedia Store Search API: pricing, parameters and code examples

`tokopedia/shop-search` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fshop-search#inspect)

**Price:** $0.003583 per run in this example (actual price may vary) · **Modes:** sync

Search Tokopedia stores by keyword to retrieve merchant metadata, verification badges, locations, and catalog preview products.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/shop-search", "keyword": "samsung"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/shop-search', {'keyword': 'samsung'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/shop-search", {
  "keyword": "samsung"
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
	result, err := c.Run(ctx, "tokopedia/shop-search", sandbase.Params{
		"keyword": "samsung",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/shop-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `official_only` | string |  | true keeps official stores only.  |

## Details

This endpoint returns a list of Tokopedia stores matching a search keyword, providing shop identifiers, domains, locations, and up to three preview products per store. Requests require a search keyword and support an optional filter for official stores. Returned shop IDs and domains can be passed into subsequent store detail, product, and review endpoints.

### Use cases

- Identify authorized Tokopedia sellers for brand protection and compliance auditing.
- Discover competitor merchants and sample catalog inventory within specific retail categories.
- Collect store IDs and shop domains to feed downstream seller analytics pipelines.
- Filter and screen local vendors based on city location and Power Merchant status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/shop-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "samsung"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words such as kopi bubuk, up to 100 characters. In shop_products it searches inside the store; in categories it filters by name. In shop_search it searches store names. |
| `official_only` | string | No | true keeps official stores only. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_search",
  "count": 10,
  "next_page_token": "pt1._yJl8T7AQPZC3_e6GiVFQyOo2mYRfc5eRIusfpI0S_OZSLNcZl1p4arUKNcwvjqcDI1XjJ-D97uacBFebfj-Bul-GjTYmPj1VwQa9D01W8Fv8g3mS7QI-9WE83K2TDPKQpw7H8H0gRAzjogZDe3ffhAd2...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "collected_at": "2026-12-27T08:45:57+00:00",
      "is_official": false,
      "is_power_merchant": true,
      "location": "Kab. Cianjur",
      "logo_url": "https://p16-uploadpedia-sg.tokopedia-static.net/tos-alisg-i-zxty12jeln-sg/seller_no_logo_0.png~tplv-zxty12jeln-resize-image:215:215.image",
      "platform": "tokopedia",
      "preview_products": [
        {
          "id": "5097840536",
          "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/img/VqbcmM/2022/7/29/ca65c12f-24e7-45ea-83fa-297625f5b4f8.jpg~tplv-aphluv4xwc-white...",
          "price": 1000000,
          "title": "psu samsung ua32fh4003r suplay",
          "url": "https://www.tokopedia.com/heruakbar/psu-samsung-ua32fh4003r-suplay"
        }
      ],
      "rank": 1,
      "shop_domain": "heruakbar",
      "shop_id": "14124606",
      "shop_name": "heruakbar",
      "shop_url": "https://www.tokopedia.com/heruakbar",
      "total_count": 86
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_id` | Unique numerical identifier for the store. |
| `results[].shop_name` | Public display name of the store. |
| `results[].shop_domain` | Username or domain slug used in the store URL. |
| `results[].location` | City or regency where the store operates. |
| `results[].is_official` | Indicates whether the seller is verified as an official brand store. |
| `results[].is_power_merchant` | Indicates whether the seller has attained Power Merchant badge status. |
| `results[].preview_products[].id` | Unique product identifier for an item displayed in the store preview list. |
| `results[].preview_products[].price` | Listing price of the preview product in Indonesian Rupiah. |
| `results[].total_count` | Total count of stores matching the query criteria. |
| `next_page_token` | Token to pass into page_token on the next request to retrieve following results. |

### Notes

- The keyword parameter accepts search strings up to 100 characters.
- Each request returns 10 stores per page, supporting pagination up to 100 pages.
- Pass next_page_token back as page_token with unchanged parameters to fetch the next page; the final page omits next_page_token.
- Pass "true" to official_only to restrict results exclusively to verified official stores.

### Pricing

$0.003583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/shop-search.json`](../../../catalog/models/tokopedia/shop-search.json) · Store page: https://www.sandbase.ai/model/tokopedia/shop-search
