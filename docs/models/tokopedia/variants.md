# Tokopedia Product Options and Stock API: pricing, parameters and code examples

`tokopedia/variants` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fvariants#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get variant groups, SKU inventory levels, and pricing details for a specific Tokopedia item using its product ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fvariants#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fvariants#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/variants", "product_id": "100520424370"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/variants', {'product_id': '100520424370'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/variants", {
  "product_id": "100520424370"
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
	result, err := c.Run(ctx, "tokopedia/variants", sandbase.Params{
		"product_id": "100520424370",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/variants` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | A product number such as 100520424370, the id on product rows.  |

## Details

This endpoint returns option categories, individual SKU combinations, stock availability, and prices for a Tokopedia product. It accepts a single product ID as the input parameter. Items without variants return an empty result set.

### Use cases

- Track inventory quantities across color and size variations for competitive monitoring.
- Inspect option-level pricing and active discounts across all item variations.
- Check availability and purchasing constraints such as minimum and maximum order quantities.
- Map internal catalog codes to seller SKU designations and variant IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/variants" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "100520424370"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | A product number such as 100520424370, the id on product rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "variants",
  "platform": "tokopedia",
  "results": {
    "collected_at": "2026-12-27T08:45:50+00:00",
    "default_product_id": "100520424370",
    "parent_product_id": "100520058532",
    "platform": "tokopedia",
    "skus": [
      {
        "campaign_type": "Kejar Diskon",
        "currency": "IDR",
        "discount_percent": 74,
        "image_url": "https://images.tokopedia.net/img/cache/700/aphluv/1997/1/1/d443ca81f6ba4438a954e45015322744~.jpeg",
        "is_buyable": true,
        "is_cod": false,
        "max_order": 4736,
        "min_order": 1,
        "option_ids": [
          "6"
        ],
        "option_names": [
          "Hitam"
        ],
        "original_price": 139000,
        "price": 36800,
        "product_id": "100520424367",
        "sku": "X5501",
        "stock_count": 4736,
        "title": "KY X55 Earphone Tidur Suara Stereo Level HiFi, Tahan Air iPX5, Mikrofon Internal, ENC Noise Reduction Layar Digital Cerdas Kontrol Sentuh untuk iPhone dan An...",
        "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-..."
      }
    ],
    "total_stock_label": "12.600",
    "variants": [
      {
        "id": "1",
        "identifier": "colour",
        "name": "warna",
        "options": [
          {
            "id": "2",
            "image_url": "https://images.tokopedia.net/img/cache/700/aphluv/1997/1/1/dcbd3e884bda4e2595b885dce273cc51~.jpeg",
            "value": "Dril"
          }
        ]
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.skus[].product_id` | The unique numerical identifier for the specific variant SKU. |
| `results.skus[].price` | The current selling price of the variant in Indonesian Rupiah. |
| `results.skus[].original_price` | The baseline price before discounts in Indonesian Rupiah. |
| `results.skus[].stock_count` | The current quantity of units available in stock for the variant. |
| `results.skus[].sku` | The seller's internal SKU identification code. |
| `results.skus[].is_buyable` | Boolean indicator showing if the SKU is currently available for ordering. |
| `results.skus[].option_names[]` | The display names for the selected variant attributes such as color or size. |
| `results.variants[].identifier` | The classification name of the option grouping, such as colour. |
| `results.total_stock_label` | The formatted text representing aggregate stock across all SKUs. |

### Notes

- The product_id parameter must be passed as a string representation of the numeric product identifier.
- Products listed without multiple options or variants return empty results.
- The size_chart field appears only when the seller has supplied one for the listing.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/variants.json`](../../../catalog/models/tokopedia/variants.json) · Store page: https://www.sandbase.ai/model/tokopedia/variants
