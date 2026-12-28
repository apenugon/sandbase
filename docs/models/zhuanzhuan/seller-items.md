# Zhuanzhuan Seller Items on Sale API: pricing, parameters and code examples

`zhuanzhuan/seller-items` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fseller-items#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List inspected items currently listed for sale by a specific Zhuanzhuan seller. Accepts a seller ID or profile URL with optional price sorting.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fseller-items#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fseller-items#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/seller-items", "seller_id": "428519868712155904"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/seller-items', {'seller_id': '428519868712155904'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/seller-items", {
  "seller_id": "428519868712155904"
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
	result, err := c.Run(ctx, "zhuanzhuan/seller-items", sandbase.Params{
		"seller_id": "428519868712155904",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/seller-items` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the results: default (the default), price_asc for lowest price first or price_desc for highest price first. In reviews: default or newest.  |
| `seller_id` | string | yes | A numeric seller ID (the seller_id returned by item_detail and seller_items), or a seller profile link with userUid=. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |

## Details

This endpoint returns inspected active listings from a targeted seller on Zhuanzhuan. Each response provides product details, cosmetic conditions, hardware specs, and pricing information. Callers supply a seller identifier and can paginate through items or order them by price.

### Use cases

- Track inventory changes and pricing strategies for specific merchants on the platform.
- Monitor second-hand device stock levels and condition grades across targeted storefronts.
- Collect listing links and hardware specifications for competitor catalog analysis.
- Aggregate active promotional discounts offered across a seller's catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/seller-items" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "428519868712155904"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | A numeric seller ID (the seller_id returned by item_detail and seller_items), or a seller profile link with userUid=. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |
| `sort` | string | No | Order of the results: default (the default), price_asc for lowest price first or price_desc for highest price first. In reviews: default or newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_items",
  "count": 16,
  "next_page_token": "pt1.IGAMBxaTFdFSGVjk6oVMRX13lID6XC2OKeG6xCIslVGJXHggef1OiSloVgC2c8eQ72cRPd6-iP8hkYx20eaiJChOCcXHgIOaIGfIoTONNcmIxl9TN5YvGhgp-xgxIJows2j6-8eycTuYD31p0OlLxwCkW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "brand_id": "18472",
      "category_id": "101",
      "category_ids": [
        "101"
      ],
      "collected_at": "2026-12-27T08:47:43+00:00",
      "condition": "8成新",
      "currency": "CNY",
      "discount_amount": 40,
      "discount_label": "满500减40",
      "final_price": 478,
      "image_url": "https://pic2.zhuanstatic.com/zhuanzh/ec81f1af-a963-41fe-be52-ea877b52af3c.jpg",
      "images": [
        "https://pic2.zhuanstatic.com/zhuanzh/ec81f1af-a963-41fe-be52-ea877b52af3c.jpg"
      ],
      "is_in_stock": true,
      "is_sold": false,
      "item_id": "2135686057260142592",
      "location": "杭州 拱墅",
      "model_id": "203118",
      "platform": "zhuanzhuan",
      "price": 518,
      "rank": 1,
      "seller_id": "428519868712155904",
      "specs": {
        "CPU": "联发科 天玑6100+",
        "刷新率": "90Hz",
        "电池容量": "5000mAh"
      },
      "status_code": "1",
      "tags": [
        "机身无痕"
      ],
      "title": "红米 13C 5G 4G+128G 星岩黑 国行 全网通",
      "total_count": 87,
      "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2135686057260142592"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of product items returned in the current page. |
| `next_page_token` | Pagination token to provide in subsequent requests to retrieve the next page of results. |
| `results[].item_id` | Unique numeric identifier for the listed item. |
| `results[].title` | Listing title displaying product name, configuration, and regional specs. |
| `results[].condition` | Inspected cosmetic condition grade of the product. |
| `results[].price` | Listed base price of the item before applicable store discounts. |
| `results[].final_price` | Calculated price after applying available discounts. |
| `results[].specs` | Key-value map containing technical specifications such as processor, refresh rate, and battery capacity. |
| `results[].total_count` | Total number of items listed across the seller's active catalog. |
| `results[].url` | Direct URL to the mobile item details page. |

### Notes

- The seller_id parameter accepts either a numeric merchant identifier or a profile URL containing userUid=.
- Results return up to 16 items per page; pass next_page_token into page_token to fetch subsequent sets.
- The sort parameter supports default, price_asc (low to high), and price_desc (high to low).

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/seller-items.json`](../../../catalog/models/zhuanzhuan/seller-items.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/seller-items
