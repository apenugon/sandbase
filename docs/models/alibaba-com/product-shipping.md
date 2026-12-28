# Alibaba.com Product Shipping Estimates API: pricing, parameters and code examples

`alibaba-com/product-shipping` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fproduct-shipping#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get shipping rates, delivery times, and fulfillment methods for an Alibaba.com product delivered to a destination country.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fproduct-shipping#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fproduct-shipping#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/product-shipping", "url": "1601725735477", "country_code": "DE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/product-shipping', {'url': '1601725735477', 'country_code': 'DE'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/product-shipping", {
  "url": "1601725735477",
  "country_code": "DE"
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
	result, err := c.Run(ctx, "alibaba-com/product-shipping", sandbase.Params{
		"url": "1601725735477",
		"country_code": "DE",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/product-shipping` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |
| `quantity` | integer |  | Number of units to ship on product_shipping, in the product's unit; without it the estimate uses the minimum order.  |
| `country_code` | string | yes | Destination country for product_shipping, as a two-letter code such as DE, US or GB. Any two-letter ISO 3166-1 country code is accepted.  |
| `ship_from_country_code` | string |  | Warehouse to ship from on product_shipping, for products stocked in several countries, as a two-letter code; CN by default. The codes a product accepts are in ship_from_country_codes, returned by product_detail.  |

## Details

This endpoint returns available shipping methods, estimated costs, transit windows, and tariff inclusion statuses for a specific item on Alibaba.com. It requires an Alibaba.com product ID or product URL alongside a two-letter destination country code. Callers can also specify a quantity and origin country code to evaluate alternate volume tiers and warehouse origins.

### Use cases

- Estimate total landing costs for wholesale goods before placing an order.
- Compare delivery timeframes between ocean freight and express courier options.
- Verify whether a supplier can ship a specific item to a target destination country.
- Calculate per-unit shipping fees based on different order quantities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/product-shipping" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1601725735477", "country_code": "DE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |
| `country_code` | string | Yes | Destination country for product_shipping, as a two-letter code such as DE, US or GB. Any two-letter ISO 3166-1 country code is accepted. |
| `quantity` | integer | No | Number of units to ship on product_shipping, in the product's unit; without it the estimate uses the minimum order. |
| `ship_from_country_code` | string | No | Warehouse to ship from on product_shipping, for products stocked in several countries, as a two-letter code; CN by default. The codes a product accepts are in ship_from_country_codes, returned by product_detail. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_shipping",
  "platform": "alibaba_intl",
  "results": {
    "collected_at": "2026-12-27T09:02:02+00:00",
    "country_code": "DE",
    "country_name": "Germany",
    "fee_label": "US$0.52",
    "is_shippable": true,
    "is_tariff_included": false,
    "lead_time_days": 7,
    "min_order_quantity": 10,
    "platform": "alibaba_intl",
    "product_id": "1601725735477",
    "quantity": 10,
    "ship_from_country_code": "CN",
    "ship_from_country_codes": [
      "CN"
    ],
    "ship_from_country_name": "China",
    "shipping_options": [
      {
        "currency": "USD",
        "delivery_days_max": 31,
        "delivery_days_min": 24,
        "delivery_label": "Transit time: Est. 24-31 days",
        "fee": 0.52,
        "fee_label": "US$0.52",
        "is_platform_logistics": false,
        "shipping_type": "OCEAN_LCL"
      }
    ],
    "unit": "pieces"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.is_shippable` | Indicates whether the product can be delivered to the specified destination country. |
| `results.is_tariff_included` | Shows whether estimated customs tariffs are included in the quoted shipping price. |
| `results.lead_time_days` | Number of days required by the seller to prepare the order before dispatch. |
| `results.quantity` | Number of product units used to calculate the shipping estimate. |
| `results.shipping_options[].shipping_type` | Logistics category used for transit, such as ocean freight or air express. |
| `results.shipping_options[].fee` | Estimated shipping cost for the selected quantity. |
| `results.shipping_options[].currency` | Currency code used for the shipping fee calculation. |
| `results.shipping_options[].delivery_days_min` | Minimum estimated number of transit days required for delivery. |
| `results.shipping_options[].delivery_days_max` | Maximum estimated number of transit days required for delivery. |
| `results.shipping_options[].is_platform_logistics` | Indicates whether the delivery method is operated directly by the platform's logistics network. |

### Notes

- The url parameter accepts either an Alibaba.com numeric product ID string or a full product detail page URL.
- Destination country_code requires an ISO 3166-1 alpha-2 two-letter format, such as DE, US, or GB.
- If quantity is omitted, the estimate automatically calculates using the product's minimum order quantity.
- The ship_from_country_code parameter defaults to CN unless an alternate origin warehouse code is provided.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/product-shipping.json`](../../../catalog/models/alibaba-com/product-shipping.json) · Store page: https://www.sandbase.ai/model/alibaba-com/product-shipping
