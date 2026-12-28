# Zhuanzhuan New Arrivals API: pricing, parameters and code examples

`zhuanzhuan/new-arrivals` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fnew-arrivals#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List newly listed secondhand merchandise across Zhuanzhuan or within a specific category, returning item details, condition ratings, and prices.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fnew-arrivals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fnew-arrivals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/new-arrivals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/new-arrivals', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/new-arrivals", {});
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
	result, err := c.Run(ctx, "zhuanzhuan/new-arrivals", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/new-arrivals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

This endpoint returns newly listed items on the platform, serving 10 items per page. Callers can supply an optional category ID to filter by category or leave it out to browse all new listings. Paging through results requires passing the received page token back on subsequent calls.

### Use cases

- Track newly listed smartphones to spot undervalued stock quickly.
- Monitor inventory additions in designer fashion categories.
- Analyze recent secondhand price spreads against original retail values.
- Ingest fresh product listings into a competitive catalog tracker.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/new-arrivals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "new_arrivals",
  "count": 10,
  "next_page_token": "pt1.yEF0MnYCJVxJUw1JVTyHS6OX8bTzXMQaOFVPHXMdJVhzFiEtDfFy2tuD7H9waT1IYwTNNFD5LWWAGRwb1Mq3HJRLDwXxnzRbNo5Ze7RpYMKT4JWN2JsqdsLixprPiu311dGyJppA1IZmLlchfHpva2PZL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "brand_id": "11509",
      "category_id": "101",
      "category_ids": [
        "101"
      ],
      "collected_at": "2026-12-27T08:48:03+00:00",
      "condition": "99新",
      "currency": "CNY",
      "final_price": 4298,
      "image_url": "https://pic1.zhuanstatic.com/zhuanzh/9b274570-6e95-4b94-91ea-6e83208fb0ff.jpg",
      "images": [
        "https://pic1.zhuanstatic.com/zhuanzh/9b274570-6e95-4b94-91ea-6e83208fb0ff.jpg"
      ],
      "is_in_stock": true,
      "is_sold": false,
      "item_id": "2129465099475898368",
      "model_id": "1516533",
      "original_price": 5499,
      "platform": "zhuanzhuan",
      "price": 4298,
      "rank": 1,
      "recent_count_label": "近期44960商品上新",
      "specs": {},
      "tags": [
        "#快速充电"
      ],
      "title": "荣耀 WIN RT2 16G+512G 红蓝Buff 国行 全网通",
      "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2129465099475898368"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].item_id` | Unique platform identifier for the listed item. |
| `results[].title` | Product title describing the item name and key specifications. |
| `results[].price` | Current listing price in Chinese Yuan. |
| `results[].original_price` | Original retail price recorded for comparison. |
| `results[].condition` | Reported condition grade of the secondhand item. |
| `results[].category_id` | Numeric platform category identifier for the product. |
| `results[].recent_count_label` | Platform summary text indicating the volume of recent additions. |
| `results[].url` | Direct URL to the item details page. |
| `next_page_token` | Pagination token required to fetch the subsequent page of listings. |

### Notes

- Omitting category_id returns newly listed items across all platform categories.
- Each page contains 10 item records.
- Pass next_page_token as page_token on the next request while keeping all other parameters identical.
- The next_page_token value is absent on the final page.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/new-arrivals.json`](../../../catalog/models/zhuanzhuan/new-arrivals.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/new-arrivals
