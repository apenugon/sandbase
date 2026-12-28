# O'Reilly Auto Parts Product Details API: pricing, parameters and code examples

`oreilly-auto-parts/product` · data API · O'Reilly Auto Parts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/o-reilly-auto-parts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=oreilly-auto-parts%2Fproduct#inspect)

**Price:** $0.01 per call · **Modes:** sync

Get specifications, retail pricing, localized stock availability, and promotional offers for an O'Reilly Auto Parts item using its product identifier.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=oreilly-auto-parts%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=oreilly-auto-parts%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oreilly-auto-parts/product", "product_id": "BSG0-SC1001"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oreilly-auto-parts/product', {'product_id': 'BSG0-SC1001'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("oreilly-auto-parts/product", {
  "product_id": "BSG0-SC1001"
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
	result, err := c.Run(ctx, "oreilly-auto-parts/product", sandbase.Params{
		"product_id": "BSG0-SC1001",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/oreilly-auto-parts/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `store_id` | string |  | Parameter defines the O'Reilly Auto Parts store to get the price and availability for. The store ID is the store number at the end of the store's page URL on O'Reilly (e.g.,…  |
| `product_id` | string | yes | Parameter defines the O'Reilly Auto Parts product to get: the 2 segments after the product's name in its page URL on O'Reilly, separated by a dash (e.g., BSG0-SC1001 for…  |

## Details

This API returns complete item details from O'Reilly Auto Parts, including brand information, part numbers, warranty terms, and active promotions. It also provides localized pickup and shipping availability based on a chosen store location. Requests require a product identifier and optionally accept a store number.

### Use cases

- Compare part specifications and warranty terms across automotive replacement components.
- Check local store stock and estimated pickup times for automotive repair supplies.
- Track promotional discounts and multi-item deals on specific replacement parts.
- Extract manufacturer part numbers, line codes, and UPCs to cross-reference catalog records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oreilly-auto-parts/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BSG0-SC1001"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Parameter defines the O'Reilly Auto Parts product to get: the 2 segments after the product's name in its page URL on O'Reilly, separated by a dash (e.g., BSG0-SC1001 for https://www.oreillyauto.com/detail/c/brakebest-select-brake-pads/brakebest-select-ceramic-brake-pads/bsg0/sc1001). It's also the product_id of the results of our [O'Reilly Auto Parts Search API](https://serpapi.com/oreilly-auto-parts-search-api). |
| `store_id` | string | No | Parameter defines the O'Reilly Auto Parts store to get the price and availability for. The store ID is the store number at the end of the store's page URL on O'Reilly (e.g., https://locations.oreillyauto.com/en-us/fl/temple-terrace/autoparts-6463.html). It defaults to 135 (Springfield, MO), the store closest to O'Reilly's headquarters. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "product_results": {
    "brand": "BrakeBest Select Brake Pads",
    "brand_information": "BrakeBest Select offers a full line of premium brake friction, as well as select hydraulic applications and hardware components, engineered to restore drivab...",
    "category": "Brake Pads",
    "deals": [
      {
        "description": "Get a set of BrakeBest Select Pro or Import Direct brake pads when you purchase (2) BrakeBest Select Pro or Import Direct rotors.",
        "end_date": "2026-12-31",
        "terms": "Get a set of BrakeBest Select Pro or Import Direct brake pads when you purchase (2) BrakeBest Select Pro or Import Direct rotors Sales tax not included. Disc...",
        "title": "FREE* with Purchase of 2 Rotors"
      }
    ],
    "description": "Brake Pads; Ceramic; BrakeBest Select ceramic pads are 100 percent Copper-Free, based on the OE friction formulation, and slotted and chamfered to reduce noi...",
    "extracted_price": 69.99,
    "fulfillment": {
      "free_shipping": true,
      "in_stock": false,
      "pickup": true,
      "pickup_time": "by 3:25 PM today",
      "shipping": true
    },
    "images": [
      "https://images-prod.oreillyauto.com/parts/img/large/obb/orly_sc1001_202_ang_primary.jpg"
    ],
    "line_code": "BB",
    "link": "https://www.oreillyauto.com/detail/c/brakebest-select-brake-pads/brakebest-select-ceramic-brake-pads/bsg0/sc1001",
    "part_number": "SC1001",
    "price": "$69.99",
    "product_id": "BSG0-SC1001",
    "product_line": "BrakeBest Select Brake Pads",
    "rating": 4.3,
    "reviews": 3,
    "specifications": [
      {
        "name": "Brake Pad Material",
        "value": "Ceramic"
      }
    ],
    "thumbnail": "https://images-prod.oreillyauto.com/parts/img/large/obb/orly_sc1001_202_ang_primary.jpg",
    "title": "BrakeBest Select Ceramic Brake Pads",
    "unit_of_measure": "per Set",
    "upc": "441769034583",
    "warranty": "Limited Lifetime Warranty"
  },
  "search_information": {
    "store_address": "1425 N Kansas Expressway, Springfield, MO 65802",
    "store_id": "135"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:25 UTC",
    "id": "6b315a315e878bd255d7f1c5",
    "json_endpoint": "https://serpapi.com/searches/ZY-8XPiBCMEnf11lzxoLap_edGiGT3k1U_ax-sSfTEI/6b315a315e878bd255d7f1c5.json",
    "markdown_endpoint": "https://serpapi.com/searches/ZY-8XPiBCMEnf11lzxoLap_edGiGT3k1U_ax-sSfTEI/6b315a315e878bd255d7f1c5.md",
    "oreilly_auto_parts_product_url": "https://www.oreillyauto.com/detail/c/x/x/bsg0/sc1001",
    "prettify_html_file": "https://serpapi.com/searches/ZY-8XPiBCMEnf11lzxoLap_edGiGT3k1U_ax-sSfTEI/6b315a315e878bd255d7f1c5.prettify",
    "processed_at": "2026-12-27 18:34:25 UTC",
    "raw_html_file": "https://serpapi.com/searches/ZY-8XPiBCMEnf11lzxoLap_edGiGT3k1U_ax-sSfTEI/6b315a315e878bd255d7f1c5.html",
    "status": "Success",
    "total_time_taken": 0.7
  },
  "search_parameters": {
    "engine": "oreilly_auto_parts_product",
    "product_id": "BSG0-SC1001",
    "store_id": "135"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_results.title` | Full name of the automotive part or product. |
| `product_results.part_number` | Manufacturer or catalog part number for the item. |
| `product_results.extracted_price` | Numeric retail price of the item. |
| `product_results.fulfillment.in_stock` | Boolean indicating whether the item is physically available at the chosen store. |
| `product_results.fulfillment.pickup_time` | Estimated time window for in-store order collection at the specified location. |
| `product_results.specifications[].name` | Technical specification or attribute label of the component. |
| `product_results.specifications[].value` | Measurement or value for the corresponding specification attribute. |
| `product_results.deals[].title` | Headline of an active promotion applicable to the item. |
| `search_information.store_id` | Store number used to evaluate local inventory and fulfillment options. |

### Notes

- The product_id requires the two URL segments following the product name on the O'Reilly website, joined by a hyphen.
- The store_id accepts numeric location codes from O'Reilly store URLs and defaults to store 135 in Springfield, Missouri when omitted.
- Fulfillment fields such as in_stock and pickup_time vary based on the supplied store location.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oreilly-auto-parts/product.json`](../../../catalog/models/oreilly-auto-parts/product.json) · Store page: https://www.sandbase.ai/model/oreilly-auto-parts/product
