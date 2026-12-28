# JD.com Product SKUs and Stock Details API: pricing, parameters and code examples

`jd/skus` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fskus#inspect)

**Price:** $0.003666–$0.3666 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List all SKU variants, inventory levels, and prices for a JD.com product using an item ID or product link.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.003666 |
| limit=100 | 0.3666 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003666 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fskus#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fskus#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/skus", "item_id": "https://item.m.jd.com/product/10232789210191.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/skus', {'item_id': 'https://item.m.jd.com/product/10232789210191.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/skus", {
  "item_id": "https://item.m.jd.com/product/10232789210191.html"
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
	result, err := c.Run(ctx, "jd/skus", sandbase.Params{
		"item_id": "https://item.m.jd.com/product/10232789210191.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/skus` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 1 rows. default `100`; range 1–100 |
| `item_id` | string | yes | Identifies one JD.com product for skus through any one of its SKUs. Pass the digit string, a JD product link (https://item.jd.com/<digits>.html, https://item.m.jd.com/product/<digits>.html, or a wqitem.jd.com page…  |

## Details

This endpoint returns a list of all SKU variations associated with a JD.com product, including specific attributes, pricing, and stock status. It requires an item ID or a standard JD.com product URL. An optional limit parameter controls the maximum number of variants returned.

### Use cases

- Track pricing and stock availability across different colors and storage configurations.
- Collect UPC barcodes and detailed variant specifications for inventory mapping.
- Monitor government subsidy eligibility and promotion flags across product models.
- Identify out-of-stock variations within a merchant listing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/skus" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "https://item.m.jd.com/product/10232789210191.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | Identifies one JD.com product for skus through any one of its SKUs. Pass the digit string, a JD product link (https://item.jd.com/<digits>.html, https://item.m.jd.com/product/<digits>.html, or a wqitem.jd.com page opened inside WeChat), or share text that contains exactly one such link; tracking parameters in the link do not matter. Short links such as 3.cn or u.jd.com are not accepted: open them in a browser first and copy the product page link. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 1 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "skus",
  "count": 12,
  "platform": "jd",
  "results": [
    {
      "brand": "华为",
      "color": "亚麻灰",
      "currency": "CNY",
      "image_url": "https://img14.360buyimg.com/n0/jfs/t1/608937/8/3446/77643/6b2dd5c3Ff592e71b/00835a05a0f899f6.jpg",
      "in_stock": false,
      "is_government_subsidy": false,
      "is_jd_self": false,
      "is_presale": false,
      "is_requested": true,
      "item_id": "10232789210191",
      "on_sale": true,
      "platform": "jd",
      "price": 6999,
      "product_id": "10035827040758",
      "properties": {
        "外观": "亚麻灰",
        "存储容量": "12GB+512GB"
      },
      "purchase_limit": 2,
      "shop_id": "16374386",
      "shop_name": "华为官方旗舰店",
      "size": "12GB+512GB",
      "stock": 0,
      "stock_state": "out_of_stock",
      "title": "HUAWEI Pura X View 华为阔直屏手机 沉浸阔直板 超轻薄长续航 阔直板手机 亚麻灰 12GB+512GB",
      "upc": "6942711320913",
      "url": "https://item.jd.com/10232789210191.html",
      "variant_count": 12
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of variant records returned in the response. |
| `results[].item_id` | Unique numeric identifier for the specific variant. |
| `results[].price` | Current listing price of the variant in the stated currency. |
| `results[].in_stock` | Indicates whether the SKU variant is currently available. |
| `results[].stock_state` | Current availability state code, such as out_of_stock. |
| `results[].properties` | Key-value pairs defining variant specifications such as color and storage capacity. |
| `results[].is_requested` | Indicates if this variant matches the specific item ID passed in the request. |
| `results[].upc` | Universal Product Code barcode number for the item. |
| `results[].is_government_subsidy` | Indicates whether government subsidy programs apply to this variant. |

### Notes

- The item_id parameter accepts numeric IDs, standard JD product links, or share text containing one URL, but does not accept shortened URLs such as 3.cn or u.jd.com.
- The limit parameter restricts the result set to between 1 and 100 items, defaulting to 100.
- Delisted products return an empty result list with an empty_reason value of item_not_found.
- Fields related to subsidies, promotions, and delivery promises can return empty depending on product status.

### Pricing

$0.003666 per block of 1 rows: the default 100 rows cost $0.3666, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/skus.json`](../../../catalog/models/jd/skus.json) · Store page: https://www.sandbase.ai/model/jd/skus
