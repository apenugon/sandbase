# Coupang Taiwan Product Search API: pricing, parameters and code examples

`coupang/search` · data API · Coupang · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coupang.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coupang%2Fsearch#inspect)

**Price:** $0.0375 per run in this example (actual price may vary) · **Modes:** sync

Search product listings on Coupang Taiwan by keyword with pricing in New Taiwan dollars, product identifiers, images, and links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0375 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0375)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupang/search", "keyword": "咖啡"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coupang/search', {'keyword': '咖啡'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coupang/search", {
  "keyword": "咖啡"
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
	result, err := c.Run(ctx, "coupang/search", sandbase.Params{
		"keyword": "咖啡",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coupang/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: relevance (default), price_asc or price_desc. With a price order the result is one page of 30.  |
| `keyword` | string | yes | Search words, up to 100 characters; Chinese or brand names work best.  |
| `max_price` | integer |  | Highest price in whole New Taiwan dollars. With it the result is one page of 30.  |
| `min_price` | integer |  | Lowest price in whole New Taiwan dollars. With it the result is one page of 30.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint retrieves product search results from Coupang Taiwan based on a keyword query. Each entry includes product and item identifiers, ranking, pricing in TWD, images, and URLs. Users can filter by price thresholds or sort listings by relevance or price.

### Use cases

- Track competitive pricing and product rank for specific brands across Coupang Taiwan.
- Extract product identifiers and image URLs to build local e-commerce catalogs.
- Monitor product availability and cost changes within targeted price bands.
- Gather direct product URLs for market research and inventory benchmarking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coupang/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "咖啡"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words, up to 100 characters; Chinese or brand names work best. |
| `max_price` | integer | No | Highest price in whole New Taiwan dollars. With it the result is one page of 30. |
| `min_price` | integer | No | Lowest price in whole New Taiwan dollars. With it the result is one page of 30. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: relevance (default), price_asc or price_desc. With a price order the result is one page of 30. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 25,
  "next_page_token": "pt1.fNdA3VzFPFc1M_5_uvraWTE66Zsr2AY4P89Iz5PBT15Ckll0Ks6I9S9qE8BToQZEsDDlwlohVltPgcNvSJeprdzoLyWxhbYwy1hN8gNCIN8dvv06GHcDafH5WktkmLtKrmkcJA4oFPNdn2AOBgnRD1KCU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "coupang",
  "results": [
    {
      "collected_at": "2026-12-27T08:38:06+00:00",
      "currency": "TWD",
      "highest_price": 0,
      "image_url": "https://img1a.coupangcdn.com/image/retail/images/512413894859186-66408227-4fe2-4035-a46e-59797170e717.png",
      "is_offline": false,
      "item_id": "471475479871503",
      "lowest_price": 0,
      "platform": "coupang",
      "price": 358,
      "product_id": "471475479855115",
      "rank": 1,
      "title": "不鏽鋼三葉咖啡布粉器 51mm 390g 黑色 1個",
      "url": "https://www.tw.coupang.com/products/471475479855115?itemId=471475479871503&vendorItemId=471475479887883",
      "vendor_item_id": "471475479887883"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of results returned in the current response. |
| `next_page_token` | Token passed into subsequent calls to retrieve the next page of results. |
| `results[].product_id` | Unique identifier of the product listing. |
| `results[].item_id` | Unique identifier of the specific product item. |
| `results[].vendor_item_id` | Vendor-specific item identifier on Coupang. |
| `results[].title` | Display title of the listed product. |
| `results[].price` | Current price of the item in New Taiwan dollars. |
| `results[].rank` | Position of the product in the search results. |
| `results[].url` | Direct web link to the product page on Coupang Taiwan. |

### Notes

- Set page_token using the next_page_token from the previous response to navigate across pages.
- Applying min_price, max_price, or a price-based sort restricts the response to a single page of 30 items.
- Search keywords accept up to 100 characters, with Chinese text or brand names providing the most accurate matches.

### Pricing

$0.0375 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coupang/search.json`](../../../catalog/models/coupang/search.json) · Store page: https://www.sandbase.ai/model/coupang/search
