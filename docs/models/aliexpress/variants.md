# AliExpress Product Variants API: pricing, parameters and code examples

`aliexpress/variants` · data API · AliExpress · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/aliexpress.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=aliexpress%2Fvariants#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up SKU-level variant options, pricing, and inventory levels for an AliExpress item using its product URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fvariants#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fvariants#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aliexpress/variants", "url": "https://www.aliexpress.com/item/3256806025886958.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('aliexpress/variants', {'url': 'https://www.aliexpress.com/item/3256806025886958.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("aliexpress/variants", {
  "url": "https://www.aliexpress.com/item/3256806025886958.html"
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
	result, err := c.Run(ctx, "aliexpress/variants", sandbase.Params{
		"url": "https://www.aliexpress.com/item/3256806025886958.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/aliexpress/variants` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target AliExpress item using a full URL (such as https://www.aliexpress.com/item/<item_id>.html); profile, variants and product_detail also accept a numeric item ID. profile and product_detail return the…  |
| `country` | string |  | The country or region code, such as US, that profile, variants and product_detail read the product for (default US, converted to uppercase). It picks the regional view of the item; it does not change your account…  |
| `currency` | string |  | The currency for the item prices returned by profile, variants and product_detail, such as USD (default USD, converted to uppercase). It changes displayed prices only and has nothing to do with how EveryInfra API calls…  |

## Details

This endpoint returns individual SKU variants for an AliExpress product, including their options, inventory counts, and price ranges. It accepts an item URL or numeric identifier, along with optional country and currency parameters to localize pricing and availability. On some responses, only SKU data and stock levels appear without full product metadata.

### Use cases

- Track inventory counts across specific size and color options for a product.
- Compare current discounted amounts against original listed values across all item SKUs.
- Monitor availability status for specific variant identifiers to alert on restocks.
- Map SKU property pairs such as color and size to their corresponding item images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/aliexpress/variants" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.aliexpress.com/item/3256806025886958.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target AliExpress item using a full URL (such as https://www.aliexpress.com/item/<item_id>.html); profile, variants and product_detail also accept a numeric item ID. profile and product_detail return the same product record (profile is not a shopper profile); variants returns a result only when the SKUs come back, and on some requests only the SKUs; reviews and ratings return reviews or the rating summary. |
| `country` | string | No | The country or region code, such as US, that profile, variants and product_detail read the product for (default US, converted to uppercase). It picks the regional view of the item; it does not change your account country or a real order's shipping address. Any two-letter ISO 3166-1 country code is accepted. |
| `currency` | string | No | The currency for the item prices returned by profile, variants and product_detail, such as USD (default USD, converted to uppercase). It changes displayed prices only and has nothing to do with how EveryInfra API calls are billed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "variants",
  "platform": "aliexpress",
  "results": {
    "currency": "USD",
    "id": "3256806025886958",
    "original_price": 11.08,
    "original_price_max": 13.85,
    "platform": "aliexpress",
    "price": 4.92,
    "price_max": 6.15,
    "seller_id": "2677467257",
    "ship_to": "US",
    "total_stock": 63,
    "url": "https://www.aliexpress.com/item/3256806025886958.html",
    "variants": [
      {
        "available": true,
        "image_url": "https://ae-pic-a1.aliexpress-media.com/kf/Sd1b109e7315a4b0bb6a0e676dbe81f11N.jpg",
        "original_price": 11.81,
        "price": 5.25,
        "properties": {
          "Color": "Dark Grey",
          "Size": "S"
        },
        "sku_id": "12000036301240276",
        "stock": 4
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The numeric identifier of the AliExpress product. |
| `results.currency` | The three-letter currency code used for all reported amounts. |
| `results.total_stock` | The total inventory count summed across all item variants. |
| `results.variants[].sku_id` | The unique identifier assigned to the specific product variant. |
| `results.variants[].available` | A boolean indicating whether the specific variant is currently in stock. |
| `results.variants[].price` | The active selling amount for the variant in the selected currency. |
| `results.variants[].original_price` | The baseline amount for the variant before discounts. |
| `results.variants[].stock` | The number of units available in inventory for the specific SKU. |
| `results.variants[].properties` | Key-value pairs defining variant attributes such as color or size. |
| `results.variants[].image_url` | The URL of the image associated with the specific variant. |

### Notes

- Accepts either a full item URL or a numeric item ID in the url parameter.
- Regional availability and currency adjust using standard two-letter ISO country codes and three-letter currency codes.
- Some responses provide SKU pricing and stock counts without top-level product names, ratings, or store details.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/aliexpress/variants.json`](../../../catalog/models/aliexpress/variants.json) · Store page: https://www.sandbase.ai/model/aliexpress/variants
