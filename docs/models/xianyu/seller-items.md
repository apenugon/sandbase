# Xianyu Seller Listings API: pricing, parameters and code examples

`xianyu/seller-items` · data API · Xianyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xianyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xianyu%2Fseller-items#inspect)

**Price:** $0.002979 per run in this example (actual price may vary) · **Modes:** sync

List active items currently on sale for a specific Xianyu seller using their seller ID or profile URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002979 |
| limit=10 | 0.002979 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002979 * Math.ceil(Math.min(10.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fseller-items#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fseller-items#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/seller-items", "seller_id": "3575855987"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xianyu/seller-items', {'seller_id': '3575855987'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xianyu/seller-items", {
  "seller_id": "3575855987"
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
	result, err := c.Run(ctx, "xianyu/seller-items", sandbase.Params{
		"seller_id": "3575855987",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xianyu/seller-items` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 10 (default 10). Billed per block of 10 rows. default `10`; range 1–10 |
| `seller_id` | string | yes | For seller_items, the Xianyu seller: a numeric seller ID (the seller_id returned by item_detail, also present on some search results) or a seller profile link https://www.goofish.com/personal?userId=<digits>. Returns…  |
| `page_token` | string |  | Page token for seller_items. Leave it out for the first page; when the response has next_page_token, pass it back unchanged as page_token, with seller_id unchanged. Tokens last 24 hours and work only for the same…  |

## Details

Retrieve active product inventory for a Xianyu merchant or user profile. Pass a numeric seller ID or personal profile link to obtain listing details such as prices, titles, images, and user interest metrics. Results can be paginated sequentially up to 1,000 items.

### Use cases

- Track active inventory and catalog changes for specific Xianyu sellers.
- Monitor asking prices and item tags across competing merchant storefronts.
- Extract product photos and listing titles for catalog aggregation.
- Evaluate user demand by inspecting buyer want counts across an account's items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xianyu/seller-items" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "3575855987"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | For seller_items, the Xianyu seller: a numeric seller ID (the seller_id returned by item_detail, also present on some search results) or a seller profile link https://www.goofish.com/personal?userId=<digits>. Returns the seller's items currently for sale; sold and delisted items are not returned. Any other format (nickname, item link, App share short link) is rejected with 422. |
| `page_token` | string | No | Page token for seller_items. Leave it out for the first page; when the response has next_page_token, pass it back unchanged as page_token, with seller_id unchanged. Tokens last 24 hours and work only for the same seller and the same account; a different seller is rejected with 422. Each page holds 10 items and is one call. You can page up to item 1,000 (page 100). Pages 1–20 (the first 200 items) can be read with synchronous requests; from page 21 on, use async: add "mode": "async" to the same request and poll GET /api/v1/jobs/{job_id}. A synchronous request for page 21 returns 422 async_required. No next_page_token (pagination.has_more is false) means you cannot page further: pagination.stop_reason is end_of_list when the seller's items for sale are exhausted, or depth_limit if this run cannot go deeper; more items may remain. Page 1 is fetched fresh on every request. Pages 2–20 are cut in order from a saved copy of the list made the first time page 2 is requested, and page 21 onward from another saved copy made the first time page 21 is requested; within one copy, pages neither repeat nor skip items. If the seller lists or delists items in the meantime, an item already given on page 1 is never given again on a later page, whichever saved copy that page is cut from. Pages 20 and 21 meet at the seam between the two saved copies: a few items given on pages 2–20 may reappear from page 21 on, and a few items may be missed, so deduplicate by item_id when you merge. |
| `limit` | integer | No | Rows to return, 1 to 10 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_items",
  "count": 9,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "xianyu",
  "results": [
    {
      "category_id": "50023914",
      "currency": "CNY",
      "delivery_text": "包邮",
      "free_shipping": true,
      "has_video": false,
      "image_url": "https://img.alicdn.com/bao/uploaded/i2/O1CN01BLfzbi1u66FdSb5nu_!!53-fleamarket.heic",
      "images": [
        "https://img.alicdn.com/bao/uploaded/i2/O1CN01BLfzbi1u66FdSb5nu_!!53-fleamarket.heic"
      ],
      "is_auction": false,
      "item_id": "850110001474",
      "platform": "xianyu",
      "price": 20,
      "seller_id": "3575855987",
      "seller_item_count": 9,
      "seller_url": "https://www.goofish.com/personal?userId=3575855987",
      "tags": [],
      "title": "司马m4配件背带扣户外背带快拆绳双点挂肩尼龙枪带，全新闲置，",
      "url": "https://www.goofish.com/item?id=850110001474",
      "want_count": 2
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].item_id` | Unique identifier of the listed item. |
| `results[].title` | Title of the item listing. |
| `results[].price` | Item price in the specified currency. |
| `results[].want_count` | Count of users who expressed interest in the item. |
| `results[].images` | List of image URLs uploaded for the product listing. |
| `results[].seller_item_count` | Total count of active listings currently offered by the seller. |
| `pagination.has_more` | Boolean flag indicating whether more result pages are available. |
| `next_page_token` | Token to pass into the next request to fetch the subsequent page of items. |

### Notes

- Accepts either a numeric seller ID or a profile URL formatted as https://www.goofish.com/personal?userId=<digits>; nicknames and item links return a 422 status.
- Returns only active items currently for sale; sold and delisted items are omitted.
- Each page returns up to 10 items, with a maximum pagination limit of 100 pages (1,000 items total).
- Pages 1 to 20 support synchronous requests, while page 21 onward requires asynchronous polling.

### Pricing

$0.002979 per block of 10 rows: the default 10 rows cost $0.002979, up to 10 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xianyu/seller-items.json`](../../../catalog/models/xianyu/seller-items.json) · Store page: https://www.sandbase.ai/model/xianyu/seller-items
