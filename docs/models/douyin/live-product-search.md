# Douyin Live Product Search API: pricing, parameters and code examples

`douyin/live-product-search` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Flive-product-search#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Search for products featured in active Douyin live broadcast rooms by keyword.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=3 | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(3.0, Math.max(1.0, (params.limit ?? 3) * 1.0)) / 3.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Flive-product-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Flive-product-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/live-product-search", "keyword": "美食"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/live-product-search', {'keyword': '美食'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/live-product-search", {
  "keyword": "美食"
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
	result, err := c.Run(ctx, "douyin/live-product-search", sandbase.Params{
		"keyword": "美食",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/live-product-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 3 (default 3). Billed per block of 3 rows. default `3`; range 1–3 |
| `keyword` | string | yes | A Douyin Mall product search phrase. Only products that carry a live tag and a live room ID at the time of the request come back; the results are not a record of what any given creator has sold on live streams.  |

## Details

Returns product listings that carry an active live stream tag and live room identifier on Douyin. Queries require a keyword and return real-time live product data rather than historical broadcast sales records.

### Use cases

- Track which items are featured in active Douyin live streams for a target keyword.
- Collect live room identifiers linked to specific product categories.
- Monitor live stream promotional titles and listed item prices.
- Identify shops currently hosting live broadcasts for specific merchandise.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/live-product-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "美食"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | A Douyin Mall product search phrase. Only products that carry a live tag and a live room ID at the time of the request come back; the results are not a record of what any given creator has sold on live streams. |
| `limit` | integer | No | Rows to return, 1 to 3 (default 3). Billed per block of 3 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "live_product_search",
  "count": 3,
  "platform": "douyin",
  "results": [
    {
      "image_url": "https://p26-item.ecombdimg.com/img/ecom-shop-material/png_m_2bb4850371cd1dce141f5018713d3be9_sx_580670_www800-800~tplv-5mmsx3fupr-resize:480:480.jpeg?biz_tag...",
      "is_live_product": true,
      "live_room_id": "7723846827216751411",
      "platform": "douyin",
      "price_cny": 2.1,
      "product_id": "3593670017591436399",
      "shop_id": "40179640",
      "sku_id": "1754724151021615",
      "source_keyword": "美食",
      "title": "喜之郎优乐美经典椰果奶茶80克大杯多口味草莓香芋下午茶冲泡饮品"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed search operation. |
| `count` | Number of product entries returned in the results list. |
| `results[].product_id` | Unique identifier of the Douyin item. |
| `results[].title` | Full text title of the product listing. |
| `results[].live_room_id` | Identifier of the active live stream room hosting the product. |
| `results[].price_cny` | Current listing price in Chinese Yuan. |
| `results[].shop_id` | Unique identifier of the merchant shop. |
| `results[].sku_id` | Stock keeping unit identifier for the specific product variant. |
| `results[].image_url` | URL link pointing to the primary product image. |

### Notes

- The limit parameter accepts an integer between 1 and 3, defaulting to 3.
- Fields such as sku_id, shop_id, and price_cny may be omitted on certain responses.
- Only products actively tagged in a live room at the exact time of query execution are returned.

### Pricing

$0.001 per block of 3 rows: the default 3 rows cost $0.001, up to 3 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/live-product-search.json`](../../../catalog/models/douyin/live-product-search.json) · Store page: https://www.sandbase.ai/model/douyin/live-product-search
