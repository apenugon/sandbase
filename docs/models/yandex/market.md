# Yandex Market Product Search API: pricing, parameters and code examples

`yandex/market` · data API · Yandex · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yandex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yandex%2Fmarket#inspect)

**Price:** $0.033584–$0.16792 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search e-commerce product listings on Yandex Market using keywords, price thresholds, and location parameters. Returns item titles, pricing, ratings, stock status, and product URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.033584 |
| limit=20 | 0.033584 |
| limit=100 | 0.16792 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.033584 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yandex%2Fmarket#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yandex%2Fmarket#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yandex/market", "keyword": "ноутбук"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yandex/market', {'keyword': 'ноутбук'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yandex/market", {
  "keyword": "ноутбук"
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
	result, err := c.Run(ctx, "yandex/market", sandbase.Params{
		"keyword": "ноутбук",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yandex/market` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | Specifies the target city slug (e.g., moscow, saint_petersburg) for the Yandex market action. Must match an allowed enum value and cannot be substituted for location on map searches.  |
| `sort` | string |  | Controls sorting order per Yandex action. Accepts relevance or distance for search; popular or top_rated for market; and newest (default), relevance, top_rated, or lowest_rated for reviews. Values cannot be used across…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `region` | string |  | Accepts a numeric city region code for the Yandex market action, defaulting to 213 (Moscow). This is an internal region identifier, not an RU country code. Providing an explicit city parameter overrides this setting.  |
| `keyword` | string | yes | Specifies search terms for Yandex actions, targeting local places in search and e-commerce items in market. Map listings and product catalogs query separate underlying datasets.  |
| `max_price` | string |  | Sets the upper price boundary for the targeted Yandex action when used in conjunction with min_price. It does not filter by maximum user rating. Filtering uses whole numbers: decimals round up (145.98 becomes 146).  |
| `min_price` | string |  | Sets the lower price limit for Yandex actions, representing product price on market and local place price tier on search. These values reflect target-platform price points rather than API usage fees. Filtering uses…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns product listings from Yandex Market matching a given keyword search query. Requests can filter results by specific cities or numeric region codes, enforce price boundaries, and sort by popularity or rating. Each result contains detailed item attributes, including current inventory counts, pricing, and merchant names.

### Use cases

- Monitor competitor product pricing and stock levels across regional Yandex Market catalogs.
- Track consumer ratings and rating counts for specific product categories or brands.
- Extract catalog listings within defined price brackets for market analysis.
- Inspect product availability and inventory numbers for specific search terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yandex/market" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "ноутбук"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search terms for Yandex actions, targeting local places in search and e-commerce items in market. Map listings and product catalogs query separate underlying datasets. |
| `city` | string | No | Specifies the target city slug (e.g., moscow, saint_petersburg) for the Yandex market action. Must match an allowed enum value and cannot be substituted for location on map searches. |
| `max_price` | string | No | Sets the upper price boundary for the targeted Yandex action when used in conjunction with min_price. It does not filter by maximum user rating. Filtering uses whole numbers: decimals round up (145.98 becomes 146). |
| `min_price` | string | No | Sets the lower price limit for Yandex actions, representing product price on market and local place price tier on search. These values reflect target-platform price points rather than API usage fees. Filtering uses whole numbers: decimals round down (39.81 becomes 39). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `region` | string | No | Accepts a numeric city region code for the Yandex market action, defaulting to 213 (Moscow). This is an internal region identifier, not an RU country code. Providing an explicit city parameter overrides this setting. |
| `sort` | string | No | Controls sorting order per Yandex action. Accepts relevance or distance for search; popular or top_rated for market; and newest (default), relevance, top_rated, or lowest_rated for reviews. Values cannot be used across different actions. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "market",
  "count": 20,
  "next_page_token": "pt1.9sMs3-JdrNS4OJsQrfvuWvAmxGe3lFq_39lDH9aLmdpdflfyezhDwV-W3N_srlWdFwidscZbGw6ljJVuizM26mApPva_X3k2yFBtA3C7bxQj16uRgDhnRn1_l440Tt_qKMN-HGCjgOeiuuC9uErhgqyyH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "yandex",
  "results": [
    {
      "currency": "RUB",
      "id": "6562192622",
      "image_url": "https://avatars.mds.yandex.net/get-mpic/22499731/pic34dc3f69c48c8ffa5bcb88c922ce97f0/600x600",
      "is_available": true,
      "platform": "yandex",
      "price": 119000,
      "rating": 4.8,
      "rating_count": 32,
      "rating_scale": 5,
      "stock": 275,
      "title": "Ноутбук Intel i3-6100U, RAM 16 GB/ 2 TB SSD, HD Graphics 520, Windows 11 Pro",
      "url": "https://market.yandex.ru/product/6562192623"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string passed to subsequent calls to retrieve the next page of results. |
| `results[].id` | Unique product identifier on Yandex Market. |
| `results[].title` | Full title and specification summary of the product. |
| `results[].price` | Current listing price of the item. |
| `results[].currency` | Currency code for the item price, such as RUB. |
| `results[].is_available` | Boolean indicator showing if the item is currently in stock. |
| `results[].stock` | Number of product units remaining in inventory. |
| `results[].rating` | Average user rating score for the item. |
| `results[].shop_name` | Merchant or store name selling the item, which may be absent on some rows. |
| `results[].url` | Direct link to the product page on Yandex Market. |

### Notes

- Pagination uses next_page_token, which remains valid for 24 hours and is absent on the last page.
- Price filtering operates on whole integers: decimals in min_price round down, while decimals in max_price round up.
- Specifying a city parameter overrides any numeric region code passed in the request.
- Certain fields such as shop_name are not present across every product row.

### Pricing

$0.033584 per block of 20 rows: the default 20 rows cost $0.033584, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yandex/market.json`](../../../catalog/models/yandex/market.json) · Store page: https://www.sandbase.ai/model/yandex/market
