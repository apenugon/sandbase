# Pinduoduo Product Search API: pricing, parameters and code examples

`pinduoduo/search` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fsearch#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

Search for products on Pinduoduo by keyword and retrieve product listings with pricing, sales estimates, and shop identifiers. Supports sorting by relevance, popularity, or price.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/search", "keyword": "蓝牙耳机"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/search', {'keyword': '蓝牙耳机'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/search", {
  "keyword": "蓝牙耳机"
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
	result, err := c.Run(ctx, "pinduoduo/search", sandbase.Params{
		"keyword": "蓝牙耳机",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order for search: relevance (the platform's default order, used when left out), popular (best-selling first), price_asc or price_desc. Other values are rejected.  |
| `keyword` | string | yes | The product keyword to search for, in Chinese as shoppers type it (for example the Chinese for Bluetooth earphones), up to 80 characters. Longer text is rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page, each page counts as one call; products…  |

## Details

This endpoint returns product search results from Pinduoduo matching a Chinese text keyword, providing 20 items per page. Each result includes product identifiers, titles, group-buy and discounted display prices, cumulative sales metrics, stock counts, and merchant metadata. Requests accept optional sorting parameters and paginate using response tokens.

### Use cases

- Track competitor pricing and discount levels across product categories on Pinduoduo.
- Monitor estimated sales volumes and stock levels for high-demand items.
- Collect product IDs and shop IDs to feed downstream detail and review queries.
- Analyze search ranking positions and service badges for specific keyword queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "蓝牙耳机"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The product keyword to search for, in Chinese as shoppers type it (for example the Chinese for Bluetooth earphones), up to 80 characters. Longer text is rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 products per page, each page counts as one call; products already given on an earlier page are left out. |
| `sort` | string | No | Sort order for search: relevance (the platform's default order, used when left out), popular (best-selling first), price_asc or price_desc. Other values are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.nc2I7pDoXHh9RmLm1V4cUeyoFXbijAYQwLhOmszMyAr4h5OvkD4PeP1C3riAyDoLpmG3hhr3QlJoh2oLeMTx7Ha6xrXBSbvUEKvaVM3k59AlmU5HF85KC4gQQAs-dCcQScJP2NRM7FYhQ8-QtYvT6m6RU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:43:04+00:00",
      "currency": "CNY",
      "display_price": 21.5,
      "display_sales_count": 29000,
      "display_sales_count_estimated": true,
      "has_coupon": false,
      "id": "1031329821886",
      "image_urls": [
        "https://img.pddpic.com/gaudit-image/2026-11-18/d386402cd5f67192d8a05ff7d8181200.jpeg"
      ],
      "platform": "pinduoduo",
      "price": 21.5,
      "rank": 1,
      "sales_count": 29160,
      "sales_count_label": "2.9万+",
      "shop_id": "707442492",
      "shop_name": "乐飞扬数码专营店",
      "shop_sn": "CgI2WRIIS0xJNU5SeWUaEDK6kdMV/eVMr2quEaXWFQEiEEzGVbpBdQmaJ9pznzJOPSwoAjAC",
      "stock_count": 630839,
      "tags": [
        "赠送只换不修"
      ],
      "title": "【影巨人】D800游戏入耳式无线蓝牙智能耳机高音质超长续航降噪",
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1031329821886"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique product identifier used for detail and review lookups. |
| `results[].title` | Full title of the product listing. |
| `results[].price` | Standard group-buy price in CNY. |
| `results[].display_price` | Price displayed on the platform after platform discounts, subsidies, and claimable coupons. |
| `results[].display_sales_count` | Estimated cumulative sales volume parsed as a numeric value. |
| `results[].stock_count` | Remaining inventory quantity available for the item. |
| `results[].shop_id` | Merchant identifier used for shop information and shop product lookups. |
| `results[].tags[]` | Service promises, shipping commitments, or ranking badges attached to the product. |
| `next_page_token` | Token to supply as page_token in the subsequent request to fetch the next page. |

### Notes

- Keywords must be provided in Chinese as shoppers type them, with a maximum length of 80 characters.
- Supported sort values are relevance (default), popular, price_asc, and price_desc.
- Pass next_page_token into page_token to retrieve following pages; rank increments continuously across pages, and duplicate products are excluded.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/search.json`](../../../catalog/models/pinduoduo/search.json) · Store page: https://www.sandbase.ai/model/pinduoduo/search
