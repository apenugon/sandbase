# Zhuanzhuan Inspected Item Search API: pricing, parameters and code examples

`zhuanzhuan/search` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fsearch#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Zhuanzhuan's officially inspected listings by keyword, category, price range, and item condition.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/search", "keyword": "iPhone 15 Pro"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/search', {'keyword': 'iPhone 15 Pro'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/search", {
  "keyword": "iPhone 15 Pro"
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
	result, err := c.Run(ctx, "zhuanzhuan/search", sandbase.Params{
		"keyword": "iPhone 15 Pro",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the results: default (the default), price_asc for lowest price first or price_desc for highest price first. In reviews: default or newest.  |
| `keyword` | string | yes | Search words: for search, item words such as iPhone 15 Pro, MacBook or Switch; for recycle_models, model words such as iPhone 15 or Mate 60. Up to 80 characters.  |
| `condition` | string |  | Condition filter for search: 99 for 99% new, 95 for 95% new, 90 for 90% new, 80 for 80% new or 70 for 70% new. Left out, every condition is included. It applies to categories graded by percentage, such as phones,…  |
| `max_price` | string |  | Highest final price in yuan (filters on final_price), 0 or more.  |
| `min_price` | string |  | Lowest final price in yuan (filters on final_price), 0 or more.  |
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |
| `category_id` | string |  | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market…  |

## Details

Returns inspected second-hand listings matching a search keyword with pricing, condition ratings, and technical specifications. Users can narrow results by category ID, condition percentage, and price limits, or sort by listed amount. Results provide up to 16 items per page with token-based pagination.

### Use cases

- Track second-hand smartphone pricing and inventory levels across condition grades.
- Compare official inspection condition ratings and hardware specs for specific electronics models.
- Find listings within specific price thresholds for consumer electronics.
- Monitor available inventory and promotional discount amounts for popular gadgets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "iPhone 15 Pro"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words: for search, item words such as iPhone 15 Pro, MacBook or Switch; for recycle_models, model words such as iPhone 15 or Mate 60. Up to 80 characters. |
| `category_id` | string | No | A Zhuanzhuan category ID such as 101 (phones), from the category_id on search and item rows. Left out, search covers every category, and trending_searches, market_price and model_reviews use 101. So do recycle_market and recycle_price_table. new_arrivals covers every category when it is left out, and categories needs it when level is brands or models. |
| `condition` | string | No | Condition filter for search: 99 for 99% new, 95 for 95% new, 90 for 90% new, 80 for 80% new or 70 for 70% new. Left out, every condition is included. It applies to categories graded by percentage, such as phones, tablets, laptops, cameras and luxury goods; game consoles and other items graded A or B return no results with it. Other values are rejected before any charge. |
| `max_price` | string | No | Highest final price in yuan (filters on final_price), 0 or more. |
| `min_price` | string | No | Lowest final price in yuan (filters on final_price), 0 or more. |
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |
| `sort` | string | No | Order of the results: default (the default), price_asc for lowest price first or price_desc for highest price first. In reviews: default or newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 16,
  "next_page_token": "pt1.L4wHf5au1J50Ffie_bFTia1Stngijj2jb3tC0ETRBAgS0y7TJipEp3jRQqr5qnLk0ABZEnBuLl1Fl5jktdsynDKoeuWAN402zd_omMUVjNa7ODgu5_az0VJqYmWWJteFbWs042ALHansfeo3AH7TIiQz8...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "brand_id": "10530",
      "category_id": "101",
      "category_ids": [
        "101"
      ],
      "collected_at": "2026-12-27T08:47:37+00:00",
      "condition": "9成新",
      "currency": "CNY",
      "discount_amount": 140,
      "final_price": 3398,
      "image_url": "https://pic2.zhuanstatic.com/zhuanzh/d95c4e06-da12-4303-b643-6a54135c6a70.jpg",
      "images": [
        "https://pic2.zhuanstatic.com/zhuanzh/d95c4e06-da12-4303-b643-6a54135c6a70.jpg"
      ],
      "is_in_stock": true,
      "is_sold": false,
      "item_id": "2137103830121518085",
      "location": "青岛 黄岛",
      "model_id": "129388",
      "platform": "zhuanzhuan",
      "price": 3538,
      "rank": 1,
      "specs": {
        "CPU": "苹果 A17 Pro",
        "充电功率": "27W",
        "刷新率": "120Hz",
        "电池容量": "3274mAh"
      },
      "status_code": "1",
      "tags": [
        "电池健康95%+"
      ],
      "title": "iPhone 15 Pro 256G 原色钛金属 国行 全网通",
      "total_count": 7240,
      "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2137103830121518085"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to pass as page_token in the next request to fetch the subsequent page of results. |
| `results[].item_id` | Unique identifier for the inspected listing. |
| `results[].title` | Full title of the listing, including model, storage, and color attributes. |
| `results[].price` | Listed price of the item in Chinese Yuan before platform promotions. |
| `results[].final_price` | Net price in Chinese Yuan after applying platform discounts. |
| `results[].condition` | Descriptive condition grade assigned to the item, such as 9成新 or 7成新. |
| `results[].specs` | Key technical specifications extracted for the item, such as processor and battery capacity. |
| `results[].is_in_stock` | Boolean flag indicating whether the item is currently available. |
| `results[].total_count` | Total number of inspected listings matching the search criteria. |

### Notes

- Each page yields up to 16 listings; pagination requires passing the next_page_token as page_token with other parameters unchanged.
- The condition filter accepts values 99, 95, 90, 80, or 70 for percentage-graded categories, but returns no rows for letter-graded items such as game consoles.
- Price filtering parameters min_price and max_price evaluate against the final_price attribute.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/search.json`](../../../catalog/models/zhuanzhuan/search.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/search
