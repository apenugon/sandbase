# Zhuanzhuan Same Model Listings Comparison API: pricing, parameters and code examples

`zhuanzhuan/product-offers` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fproduct-offers#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Look up and compare active listings of the same model on Zhuanzhuan using an item identifier or link. Returns up to ten comparable items alongside price differences, condition ratings, and inventory metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fproduct-offers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhuanzhuan%2Fproduct-offers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/product-offers", "url": "2135567616778997761"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/product-offers', {'url': '2135567616778997761'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhuanzhuan/product-offers", {
  "url": "2135567616778997761"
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
	result, err := c.Run(ctx, "zhuanzhuan/product-offers", sandbase.Params{
		"url": "2135567616778997761",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhuanzhuan/product-offers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhuanzhuan item link such as https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953, the item number alone (the item_id on search and seller_items rows), or a whole shared message.…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves alternative listings for the same product model on Zhuanzhuan, starting with the reference item itself. Users supply a product link, raw item identifier, or shared text string to fetch comparative price and condition data. It provides up to ten competing listings per call without pagination.

### Use cases

- Track price spreads across different conditions for a specific product model.
- Identify cheaper alternative listings for a target secondhand item.
- Evaluate market inventory levels and review counts for a specific hardware model.
- Benchmark seller pricing against competing units of the same model.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/product-offers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "2135567616778997761"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhuanzhuan item link such as https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953, the item number alone (the item_id on search and seller_items rows), or a whole shared message. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_offers",
  "count": 10,
  "platform": "zhuanzhuan",
  "results": [
    {
      "category_id": "101",
      "collected_at": "2026-12-27T08:47:58+00:00",
      "condition": "9成新",
      "currency": "CNY",
      "image_url": "https://pic3.zhuanstatic.com/zhuanzh/21efed68-9d71-4d81-8cc4-cdb74e2f147d.jpg",
      "in_stock_count": 8313,
      "is_current": true,
      "item_id": "2135567616778997761",
      "model_id": "129387",
      "platform": "zhuanzhuan",
      "price": 3048,
      "price_diff_label": "当前商品",
      "rank": 1,
      "satisfaction_label": "好评率 99.8%",
      "satisfaction_rate": 99.8,
      "total_reviews": 410234,
      "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2135567616778997761"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of listing objects returned in the response array. |
| `results[].item_id` | The unique numerical identifier for the specific item listing. |
| `results[].price` | The listing price in Chinese yuan. |
| `results[].condition` | The cosmetic condition grade assigned to the listed unit. |
| `results[].price_diff_label` | The price variation relative to the queried item or a label indicating it is the current item. |
| `results[].is_current` | A flag indicating whether this entry represents the reference item provided in the request. |
| `results[].in_stock_count` | The total quantity of units of this model currently listed for sale. |
| `results[].satisfaction_rate` | The percentage score representing positive customer ratings for the offering. |
| `results[].total_reviews` | The aggregate count of customer reviews associated with the product model. |

### Notes

- Accepts a full Zhuanzhuan item link, a raw numeric item identifier, or a shared message text in the url parameter.
- Returns up to ten listings per query with the requested item ranked first; no pagination is supported.
- Returns an empty results array if no other units of the model are currently listed.
- The optional limit parameter restricts the number of returned entries but does not fetch additional records beyond the default set.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/product-offers.json`](../../../catalog/models/zhuanzhuan/product-offers.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/product-offers
