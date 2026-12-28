# Coupang Popular and Discounted Products API: pricing, parameters and code examples

`coupang/ranking` · data API · Coupang · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coupang.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coupang%2Franking#inspect)

**Price:** $0.044646 per run in this example (actual price may vary) · **Modes:** sync

List popular items, recent price drops, or listings below their usual prices on Coupang Korea. Filter by list type and paginate through results using page tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.044646 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.044646)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Franking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Franking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupang/ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coupang/ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coupang/ranking", {});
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
	result, err := c.Run(ctx, "coupang/ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coupang/ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `list_type` | string |  | Which list: popular (default, one page), price_drops (price just fell) or below_usual (below its usual price).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This API returns trending products, items with recent price drops, or listings priced below their typical rate on Coupang Korea. Each result includes pricing in South Korean won, discount metrics, ratings, and product identifiers. Requests accept an optional list type filter and a pagination token for accessing subsequent pages.

### Use cases

- Track real-time price reductions on Coupang to detect steep consumer discounts.
- Monitor top-ranked Korean retail products to analyze current consumer shopping trends.
- Identify items selling at all-time low prices for competitor benchmarking.
- Gather product titles, customer ratings, and review counts for e-commerce catalog research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coupang/ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `list_type` | string | No | Which list: popular (default, one page), price_drops (price just fell) or below_usual (below its usual price). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ranking",
  "count": 20,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "coupang",
  "results": [
    {
      "collected_at": "2026-12-27T08:38:10+00:00",
      "currency": "KRW",
      "discount_pct": 50,
      "has_discount": true,
      "image_url": "https://thumbnail.coupangcdn.com/thumbnails/remote/300x300ex/image/vendor_inventory/9f9b/1dfe421cee6db0161c3359693fe429cd30e82d351cebe4d8308dc27de6cf.jpg",
      "is_all_time_low": true,
      "is_almost_sold_out": false,
      "item_id": "24367268876",
      "platform": "coupang",
      "price": 41750,
      "product_id": "8423575385",
      "rank": 1,
      "rating": 4.5,
      "rating_scale": 5,
      "title": "Claiks 높이조절 전동책상 모션데스크 공부 사무용 컴퓨터 책상 조절 스탠드 테이블, 블랙",
      "url": "https://www.coupang.com/vp/products/8423575385?itemId=24367268876&vendorItemId=94530587286",
      "vendor_item_id": "94530587286"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].product_id` | Coupang product catalog identifier. |
| `results[].item_id` | Specific item identifier for the product variant. |
| `results[].title` | Product title and packaging description. |
| `results[].price` | Current product price in South Korean won. |
| `results[].discount_pct` | Percentage discount applied to the product listing. |
| `results[].is_all_time_low` | Boolean flag indicating if the current price is the lowest recorded. |
| `results[].rating` | Average customer review rating score. |
| `results[].review_count` | Total count of customer reviews, if available. |
| `next_page_token` | Pagination token required to fetch the next page, or null on the final page. |

### Notes

- Set list_type to popular, price_drops, or below_usual.
- The default popular list returns a single page where next_page_token is null.
- Pass next_page_token into page_token with all other parameters unchanged to retrieve subsequent pages.

### Pricing

$0.044646 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coupang/ranking.json`](../../../catalog/models/coupang/ranking.json) · Store page: https://www.sandbase.ai/model/coupang/ranking
