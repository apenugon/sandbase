# Tokopedia Today's Deals API: pricing, parameters and code examples

`tokopedia/deals` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fdeals#inspect)

**Price:** $0.007188 per run in this example (actual price may vary) · **Modes:** sync

List discounted products and active promotions from Tokopedia's daily deals showcase by category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fdeals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fdeals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/deals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/deals', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/deals", {});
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
	result, err := c.Run(ctx, "tokopedia/deals", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/deals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string |  | One tab of today's deals: all (default), all_promos (the Semua Promo tab, about 20 products), food_drink, health, home_kitchen, electronics, beauty.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves daily deals and promotional listings featured on Tokopedia, including pricing, discount rates, ratings, and merchant details. Requests can target specific product categories such as electronics, health, and beauty. Results are delivered in batches of up to 20 items per page.

### Use cases

- Track daily price drops and discount percentages across specific product categories.
- Aggregate featured deal links and images for promotional catalog feeds.
- Monitor merchant participation and sales velocity across ongoing marketplace promos.
- Compare standard listing prices against promotional deal prices to evaluate discount depth.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/deals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | One tab of today's deals: all (default), all_promos (the Semua Promo tab, about 20 products), food_drink, health, home_kitchen, electronics, beauty. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "deals",
  "count": 20,
  "next_page_token": "pt1.GCNyZU_o9NgTSwiRzAcBAS9N8Lj7llET-fohiJiuXcdfjkKn4vs1gCOcPa6KENNsszvk3I-dmAE1jYywnnxKQ3D4tUxG4zy6BI14747Ve4SKjJSWR65SF1gPXyNhezJrMpP0k9gE4Hb2B5tNLkjsAPOQf...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tokopedia",
  "results": [
    {
      "badges": [
        "HAMMERSTOUT"
      ],
      "category_id": "1834",
      "collected_at": "2026-12-27T08:45:55+00:00",
      "currency": "IDR",
      "discount_percent": 56,
      "id": "103226750805",
      "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/b4934e1e13d04450bd82260665d9dd94~tplv-aphluv4xwc-white-pad-v1:200:200.jpeg?lk3s=67a...",
      "is_in_stock": true,
      "location": "Kota Bandung",
      "original_price": 750000,
      "platform": "tokopedia",
      "price": 327500,
      "product_key": "hammerstout-osh-zipper-hoodie-1735049649551214125-1735049813671118381",
      "rank": 1,
      "rating_score": 5,
      "review_count": 3,
      "sales_count_label": "11 terjual",
      "shop_domain": "hammerstout",
      "shop_id": "3715070",
      "shop_name": "HAMMERSTOUT",
      "shop_tier": 2,
      "shop_url": "https://www.tokopedia.com/hammerstout",
      "title": "Hammerstout - Osh - Zipper Hoodie",
      "total_count": 96,
      "url": "https://www.tokopedia.com/hammerstout/hammerstout-osh-zipper-hoodie-1735049649551214125-1735049813671118381"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier on the platform. |
| `results[].title` | Full title of the promotional product. |
| `results[].price` | Current promotional price in Indonesian Rupiah (IDR). |
| `results[].original_price` | Strikethrough price in IDR prior to the applied discount. |
| `results[].discount_percent` | Discount percentage calculated from the original price. |
| `results[].sales_count_label` | Sold item count formatted as text by the platform. |
| `results[].shop_name` | Name of the store listing the product. |
| `results[].location` | City or administrative area of the seller. |
| `next_page_token` | Token to pass into the next request to fetch the subsequent page of results. |

### Notes

- Omit page_token on the first call, then pass back next_page_token without altering category parameters to browse up to 50 pages.
- The fields original_price and discount_percent appear only when an item displays a crossed-out standard price.
- Category values are restricted to all, all_promos, food_drink, health, home_kitchen, electronics, and beauty.

### Pricing

$0.007188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/deals.json`](../../../catalog/models/tokopedia/deals.json) · Store page: https://www.sandbase.ai/model/tokopedia/deals
