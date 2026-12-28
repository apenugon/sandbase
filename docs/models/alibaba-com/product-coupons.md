# Alibaba.com Product Coupons API: pricing, parameters and code examples

`alibaba-com/product-coupons` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fproduct-coupons#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get active discounts and promotional vouchers listed on an Alibaba.com product page using a product ID or product URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fproduct-coupons#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fproduct-coupons#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/product-coupons", "url": "1601008104674"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/product-coupons', {'url': '1601008104674'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/product-coupons", {
  "url": "1601008104674"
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
	result, err := c.Run(ctx, "alibaba-com/product-coupons", sandbase.Params{
		"url": "1601008104674",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/product-coupons` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves all available coupons displayed on an Alibaba.com product page, detailing discount sizes, minimum order thresholds, and active time windows. It requires a numeric product ID or full product link as input. When a product page has no active vouchers, the endpoint returns an empty result set.

### Use cases

- Track store-level promotional tiers and minimum order requirements across competing suppliers.
- Calculate estimated final order costs by factoring in active shop discounts.
- Monitor remaining coupon balances to assess promotional inventory depletion over time.
- Audit supplier discount offerings across different item categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/product-coupons" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1601008104674"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_coupons",
  "count": 3,
  "platform": "alibaba_intl",
  "results": [
    {
      "collected_at": "2026-12-27T09:02:05+00:00",
      "coupon_type": "amount",
      "currency": "USD",
      "description": "Min. spend: $200 (excl. shipping)",
      "discount_amount": 5,
      "end_at": "2027-01-01T07:59:59+00:00",
      "id": "63729169",
      "min_spend": 200,
      "platform": "alibaba_intl",
      "rank": 1,
      "remaining_count": 7,
      "scope": "shop",
      "scope_label": "Valid for products in this store only",
      "source": "shop",
      "start_at": "2026-12-02T08:00:00+00:00",
      "title": "$5 off",
      "total_count": 9,
      "valid_period_label": "12/02/2026, 12:00 AM - 12/31/2026, 11:59 PM"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the promotional coupon. |
| `results[].title` | Display title describing the primary discount offer. |
| `results[].coupon_type` | Structure of the discount, indicating whether it applies as a fixed amount or percentage. |
| `results[].discount_amount` | Numerical discount value subtracted from the order subtotal. |
| `results[].min_spend` | Minimum required order value before the discount can be applied. |
| `results[].remaining_count` | Number of available coupon claims left for users to claim. |
| `results[].total_count` | Total allocation of coupons issued for this promotion. |
| `results[].scope` | Coverage level where the discount is valid, such as store-wide or platform-wide. |
| `results[].start_at` | ISO 8601 timestamp marking when the coupon becomes valid. |
| `results[].end_at` | ISO 8601 timestamp marking when the coupon expires. |

### Notes

- Input the url parameter as a numeric product ID string or a full Alibaba.com product detail link.
- Many product pages contain no active promotions, which returns an empty results list.
- Setting the limit parameter truncates the number of returned coupon objects.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/product-coupons.json`](../../../catalog/models/alibaba-com/product-coupons.json) · Store page: https://www.sandbase.ai/model/alibaba-com/product-coupons
