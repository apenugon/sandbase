# SHEIN Product Details API: pricing, parameters and code examples

`shein/product` · data API · SHEIN · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shein.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shein%2Fproduct#inspect)

**Price:** variable (reference: $0.0048) · **Modes:** sync

Look up comprehensive product details for a SHEIN US catalog item using its product ID. Get pricing, stock counts, size variants, specifications, and media URLs in a single response.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0048**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shein%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shein%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shein/product", "productId": "462679564"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shein/product', {'productId': '462679564'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shein/product", {
  "productId": "462679564"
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
	result, err := c.Run(ctx, "shein/product", sandbase.Params{
		"productId": "462679564",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shein/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `productId` | string | yes | Shein product id (goods_id), the number at the end of the product URL (https://us.shein.com/<name>-p-<id>.html), e.g. 462679564. The Shein Search SKU returns it as productId.  |

## Details

This endpoint provides complete product data for items listed on the SHEIN US store. It requires a single numeric product ID found in product URLs or search responses. The response contains item metadata such as category, current and original pricing, stock availability by size, and image links.

### Use cases

- Monitor stock levels and availability across individual clothing sizes.
- Track price changes and discounts for specific product listings over time.
- Extract product specifications and material attributes for catalog enrichment.
- Retrieve product image and video links for digital asset archival.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shein/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"productId": "462679564"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `productId` | string | Yes | Shein product id (goods_id), the number at the end of the product URL (https://us.shein.com/<name>-p-<id>.html), e.g. 462679564. The Shein Search SKU returns it as productId. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "category": "Women Dresses",
        "currency": "USD",
        "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/11/19/81/1795052882a6a92bf350ab6723611eb88e4a56ba1c_thumbnail_405x552.jpg",
        "images": [
          "https://img.ltwebstatic.com/v4/j/spmp/2026/11/19/81/1795052882a6a92bf350ab6723611eb88e4a56ba1c_thumbnail_405x552.jpg"
        ],
        "inStock": true,
        "originalPrice": 20.79,
        "price": 17.75,
        "productId": "462679564",
        "quantityAvailable": 80,
        "sizes": [
          {
            "inStock": true,
            "originalPrice": null,
            "price": null,
            "quantityAvailable": 20,
            "size": "XS",
            "skuId": "I5modr0fd74wro"
          }
        ],
        "specifications": [
          {
            "name": "Details",
            "value": "Backless"
          }
        ],
        "storeName": "Misty Glow",
        "title": "New Beach Women's Summer Dress, Elegant Women's Dress, Lightweight Slightly Sheer Woven Spaghetti Strap Backless Dress In Yellow, Suitable For Commuting, Par...",
        "url": "https://us.shein.com/x-p-462679564.html",
        "video": "https://api-shein.shein.com/h5/playVimeo?video_url=1790243451c4e8996ddde226dd7d146c20343e6910.mp4"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested product was located. |
| `data.items[].productId` | Unique product identifier from SHEIN. |
| `data.items[].title` | Full name or title of the product listing. |
| `data.items[].price` | Current listing price of the item. |
| `data.items[].originalPrice` | Original list price before discounts. |
| `data.items[].quantityAvailable` | Total units available in inventory across all variants. |
| `data.items[].sizes[].size` | Label of the size variant. |
| `data.items[].sizes[].quantityAvailable` | Units available in inventory for the specific size variant. |
| `data.items[].specifications[].name` | Name of the item specification or attribute. |
| `data.items[].images[]` | URL pointing to a gallery image for the product. |

### Notes

- The productId parameter must be the numeric identifier from the product URL.
- The found field indicates whether the item exists in the US store catalog.
- Prices and stock numbers inside individual size objects can be null if pricing is uniform across all variants.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0048 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shein/product.json`](../../../catalog/models/shein/product.json) · Store page: https://www.sandbase.ai/model/shein/product
