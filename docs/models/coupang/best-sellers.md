# Coupang Taiwan Best Sellers API: pricing, parameters and code examples

`coupang/best-sellers` · data API · Coupang · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coupang.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coupang%2Fbest-sellers#inspect)

**Price:** $0.042605 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked products in specific Coupang Taiwan categories along with pricing, stock status, and Rocket delivery indicators.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.042605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.042605)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fbest-sellers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coupang%2Fbest-sellers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coupang/best-sellers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coupang/best-sellers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coupang/best-sellers", {});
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
	result, err := c.Run(ctx, "coupang/best-sellers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coupang/best-sellers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category` | string |  | Category of Coupang Taiwan, such as food, beauty, baby or pets; mobile when left out.  |

## Details

This endpoint retrieves top-selling items from Coupang Taiwan for a chosen department, such as mobile, food, or beauty. Each result provides product identifiers, titles, sales ranks, prices, and stock availability. Requests accept an optional category identifier and a limit to restrict the number of items returned.

### Use cases

- Track top-ranked consumer electronics and mobile accessories in Taiwan.
- Monitor stock availability and sold-out states for trending retail goods.
- Audit which top-selling items qualify for Coupang Rocket delivery.
- Analyze competitor product positioning across specific marketplace categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coupang/best-sellers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Category of Coupang Taiwan, such as food, beauty, baby or pets; mobile when left out. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "best_sellers",
  "count": 30,
  "platform": "coupang",
  "results": [
    {
      "category_code": "MOBILE",
      "category_title": "手機",
      "collected_at": "2026-12-27T08:38:07+00:00",
      "currency": "TWD",
      "image_url": "https://thumbnail.coupangcdn.com/thumbnails/remote/492x492ex/image/retail/images/38928291234569-f9148b3f-a789-4b0c-a175-2d17e16966f4.jpg",
      "is_global": false,
      "is_rocket": true,
      "is_sold_out": false,
      "is_sponsored": false,
      "item_id": "491825643028488",
      "platform": "coupang",
      "price": 130,
      "product_id": "687884264652839",
      "rank": 1,
      "title": "POLYWELL 寶利威爾 Type-C-Type-C 60W PD編織快充線 2m 灰白色 1條 PW15-W45-M804",
      "url": "https://www.tw.coupang.com/products/687884264652839?itemId=491825643028488&vendorItemId=491825643044870",
      "vendor_item_id": "491825643044870"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of products returned in the current response. |
| `results[].rank` | Position of the product on the category best-seller leaderboard. |
| `results[].title` | Product title as displayed on Coupang Taiwan. |
| `results[].price` | Current listing price of the item. |
| `results[].currency` | Three-letter currency code for the price, such as TWD. |
| `results[].is_rocket` | Indicates whether the product qualifies for Coupang Rocket fast delivery. |
| `results[].is_sold_out` | Indicates whether the item is currently out of stock. |
| `results[].product_id` | Unique platform identifier for the product. |
| `results[].url` | Direct link to the product listing on Coupang Taiwan. |

### Notes

- Omitting the category parameter defaults the query to the mobile category.
- A standard call returns approximately 30 best-selling items.
- The limit parameter only trims the results returned from the single call and does not paginate or fetch additional records.

### Pricing

$0.042605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coupang/best-sellers.json`](../../../catalog/models/coupang/best-sellers.json) · Store page: https://www.sandbase.ai/model/coupang/best-sellers
