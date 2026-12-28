# Wildberries Product Details API: pricing, parameters and code examples

`wildberries/product-detail` · data API · Wildberries · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wildberries.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wildberries%2Fproduct-detail#inspect)

**Price:** $0.001249 per run in this example (actual price may vary) · **Modes:** sync

Look up listing information, specifications, image URLs, and sizing tables for a Wildberries product using its numeric identifier or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wildberries/product-detail", "product_id": "146972802"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wildberries/product-detail', {'product_id': '146972802'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wildberries/product-detail", {
  "product_id": "146972802"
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
	result, err := c.Run(ctx, "wildberries/product-detail", sandbase.Params{
		"product_id": "146972802",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wildberries/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | Product number, such as 146972802, or the product's wildberries.ru link.  |

## Details

This endpoint returns comprehensive catalog details for an individual Wildberries listing, including brand, category, description, and vendor code. It also includes full image links, technical specifications, and structured sizing data. Input can be supplied as a numeric product ID or a direct web URL.

### Use cases

- Extract category classifications and material compositions for market research.
- Collect sizing charts and measurement tables for e-commerce catalog standardization.
- Retrieve high-resolution product image URLs for computer vision training sets.
- Track vendor codes and brand assignments across competitor merchandise.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wildberries/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "146972802"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Product number, such as 146972802, or the product's wildberries.ru link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "wildberries",
  "results": {
    "brand": "WELLURA",
    "category": "Трусы",
    "color_variant_count": 8,
    "currency": "RUB",
    "description": "Трусы женские набор из хлопка - это прекрасный выбор для женщин, которые ценят комфорт и стиль. Комплект состоит из трусов женских больших размеров с высокой...",
    "group_id": "169127895",
    "has_video": true,
    "image_urls": [
      "https://basket-10.wbbasket.ru/vol1469/part146972/146972802/images/big/1.webp"
    ],
    "platform": "wildberries",
    "product_id": "146972802",
    "root_category": "Белье",
    "seller_id": "1197867",
    "size_table": {
      "details_props": [
        "RU"
      ],
      "values": [
        {
          "chrt_id": "247208956",
          "details": [
            "44-46"
          ],
          "tech_size": "XL"
        }
      ]
    },
    "specs": [
      {
        "name": "Состав",
        "value": "хлопок - 95%; Лайкра - 5%"
      }
    ],
    "title": "Трусы набор хлопок высокие 4 шт",
    "url": "https://www.wildberries.ru/catalog/146972802/detail.aspx",
    "vendor_code": "727-3/белбежрозфио"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Title of the product listing. |
| `results.brand` | Brand name associated with the product. |
| `results.category` | Immediate category name of the item. |
| `results.description` | Full text description of the product listing. |
| `results.image_urls[]` | Direct URL to a product photograph. |
| `results.specs[].name` | Attribute name for a product specification. |
| `results.specs[].value` | Attribute value for a product specification. |
| `results.size_table.values[].tech_size` | Standard size label for the item, such as XL or 2XL. |
| `results.vendor_code` | Seller-provided article or model number. |

### Notes

- Accepts either a numeric product ID string or a complete wildberries.ru catalog URL.
- Real-time stock counts and live selling prices are excluded from the output.
- The presence of the size_table object depends on whether sizing data exists for the product category.

### Pricing

$0.001249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wildberries/product-detail.json`](../../../catalog/models/wildberries/product-detail.json) · Store page: https://www.sandbase.ai/model/wildberries/product-detail
