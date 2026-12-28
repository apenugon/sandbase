# Pinterest Product Search API: pricing, parameters and code examples

`pinterest/product-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fproduct-search#inspect)

**Price:** $0.032396 per run in this example (actual price may vary) · **Modes:** sync

Search Pinterest for shoppable product pins matching specific keywords, price boundaries, and retailer domains.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.032396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.032396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fproduct-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fproduct-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/product-search", "keyword": "sofa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/product-search', {'keyword': 'sofa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/product-search", {
  "keyword": "sofa"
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
	result, err := c.Run(ctx, "pinterest/product-search", sandbase.Params{
		"keyword": "sofa",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/product-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to search Pinterest products for, up to 100 characters.  |
| `retailer` | string |  | Only products from this retailer's site, given as a domain such as etsy.com (search_refinements with scope=products lists retailer domains). Stores on subdomains count too.  |
| `price_max` | string |  | Highest price; leave it out for no limit. It must not be below price_min.  |
| `price_min` | string |  | Lowest price, in the platform's currency (usually USD), with up to two decimals. Prices start at 1, so 0 is the same as leaving it out.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the same keyword, price and retailer filters as on the first page. Each page counts as one call.  |

## Details

This endpoint returns product pins from Pinterest based on text search queries. Users can filter results by minimum price, maximum price, and specific merchant domains. It provides product metadata including titles, prices, merchant details, pin metrics, and source URLs.

### Use cases

- Track product pricing and catalog availability across major retail domains on Pinterest.
- Gather image assets and product titles for e-commerce competitive research.
- Monitor user engagement metrics like repins and saves on specific commercial items.
- Discover merchant product listings within a set price range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/product-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "sofa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to search Pinterest products for, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the same keyword, price and retailer filters as on the first page. Each page counts as one call. |
| `price_max` | string | No | Highest price; leave it out for no limit. It must not be below price_min. |
| `price_min` | string | No | Lowest price, in the platform's currency (usually USD), with up to two decimals. Prices start at 1, so 0 is the same as leaving it out. |
| `retailer` | string | No | Only products from this retailer's site, given as a domain such as etsy.com (search_refinements with scope=products lists retailer domains). Stores on subdomains count too. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_search",
  "count": 25,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "depth_limit"
  },
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "a living room with a blue couch and coffee table in front of a large window",
      "author_avatar_url": "https://s.pinimg.com/images/user/default_140.png",
      "author_follower_count": 21,
      "author_id": "448671319035221057",
      "author_is_verified": false,
      "author_name": "Maria Matos",
      "author_url": "https://www.pinterest.com/cartagena5/",
      "author_username": "cartagena5",
      "board_id": "448671250316859502",
      "board_name": "Baia Kristal",
      "board_url": "https://www.pinterest.com/cartagena5/baia-kristal/",
      "collected_at": "2026-12-27T18:14:55+00:00",
      "comment_count": 0,
      "creator_id": "48062058431775417",
      "creator_name": "Wayfair",
      "creator_username": "wayfair",
      "dominant_color": "#8f7763",
      "external_link": "https://www.wayfair.com/Latitude-Run%C2%AE--82-Inches-Boucle-Sherpa-Sofa-with-Deep-Seating-and-Removable-Cushions-for-Ultimate-Comfort-X234238970-L305-K~W123...",
      "has_shop_product": true,
      "height": 400,
      "id": "e1_AfqPShySYq9XcuFpqvvyhhI4FBjz-i2i-t5m3M4U2lupihjWvZZB",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/3a/d0/a4/3ad0a4c9dac5c46732832849e89160fd.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/3a/d0/a4/3ad0a4c9dac5c46732832849e89160fd.jpg"
      ],
      "is_ad": false,
      "is_in_stock": true,
      "is_repost": true,
      "link_site_name": "Wayfair",
      "link_title": "82 Inches Boucle Sherpa Sofa - Plush, Oversized Seating with Faux Sherpa Texture for Cozy Comfort and Stylish Living 26.5 H x 82.0 W x 32.25 D in Navy Blue B...",
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2026-12-15T00:31:32+00:00",
      "price": {
        "currency": "USD",
        "value": 929.99
      },
      "product_id": "2456862b-d10b-4b4e-9c48-17d305b05602",
      "product_name": "82 Inches Boucle Sherpa Sofa - Plush, Oversized Seating with Faux Sherpa Texture for Cozy Comfort and Stylish Living 26.5 H x 82.0 W x 32.25 D in Navy Blue B...",
      "rank": 1,
      "reaction_count": 0,
      "repin_count": 2,
      "save_count": 2,
      "source_domain": "wayfair.com"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].product_name` | The name or headline of the listed product item. |
| `results[].price.value` | The numeric price value of the product. |
| `results[].price.currency` | The currency code used for the product price, typically USD. |
| `results[].source_domain` | The web domain of the merchant offering the product. |
| `results[].external_link` | The outbound URL pointing directly to the merchant product page. |
| `results[].is_in_stock` | Indicates whether the merchant currently lists the product as available. |
| `results[].save_count` | The total number of times Pinterest users have saved the pin. |
| `results[].image_url` | The direct URL to the primary image file representing the product pin. |
| `pagination.has_more` | Indicates whether additional pages of results remain. |

### Notes

- The keyword parameter accepts up to 100 characters.
- Pagination uses next_page_token passed as page_token on subsequent calls while retaining the original filters.
- The price_min and price_max parameters define price thresholds and must have price_max greater than or equal to price_min.
- Retailer filtering accepts full domain strings such as wayfair.com or target.com.

### Pricing

$0.032396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/product-search.json`](../../../catalog/models/pinterest/product-search.json) · Store page: https://www.sandbase.ai/model/pinterest/product-search
