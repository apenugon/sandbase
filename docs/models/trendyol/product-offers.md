# Trendyol Product Seller Offers API: pricing, parameters and code examples

`trendyol/product-offers` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fproduct-offers#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List all active seller offers for a single Trendyol product sorted from lowest to highest price. Provide a product URL or product ID to retrieve store names, prices, ratings, and buybox status.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fproduct-offers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fproduct-offers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/product-offers", "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/product-offers', {'url': 'https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/product-offers", {
  "url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"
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
	result, err := c.Run(ctx, "trendyol/product-offers", sandbase.Params{
		"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/product-offers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns every merchant offer associated with a specific Trendyol product, sorted by price in ascending order. It delivers store names, pricing in Turkish lira, delivery attributes, inventory status, and buybox designations. Queries require either a full Trendyol product link or a numeric product ID.

### Use cases

- Track merchant pricing and discounts across every store listing the same product.
- Identify which seller currently holds the default buybox position on the item page.
- Monitor stock availability and free shipping options across competing merchants.
- Analyze the difference between minimum and maximum listing prices for a given item.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/product-offers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_offers",
  "count": 23,
  "platform": "trendyol",
  "results": [
    {
      "barcode": "8681438104229",
      "collected_at": "2026-12-27T08:46:04+00:00",
      "currency": "TRY",
      "discount_percent": 0,
      "is_buybox": true,
      "is_free_shipping": true,
      "is_in_stock": true,
      "listing_id": "d8c3ae40806b402d9de6b021139ebbcf",
      "location": "İstanbul, Türkiye",
      "logo_url": "https://cdn.dsmcdn.com/seller-store/uploads/120843/b5a23e63-1565-4d31-9e85-24883925b937.jpeg",
      "max_price": 1427.64,
      "min_price": 679,
      "official_name": "ÖZEN INTERNATIONAL İÇ VE DIŞ TİCARET ANONİM ŞİRKETİ",
      "original_price": 679,
      "platform": "trendyol",
      "price": 679,
      "product_id": "33126417",
      "product_title": "Kmx-3608 El Mikseri",
      "rank": 1,
      "rating_score": 9.3,
      "shop_id": "120843",
      "shop_name": "ONUR MARKET",
      "total_sellers": 23,
      "variant_count": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of seller offers returned in the response array. |
| `results[].shop_id` | Unique merchant identifier assigned by Trendyol. |
| `results[].shop_name` | Display name of the merchant store. |
| `results[].price` | Current selling price in Turkish lira. |
| `results[].original_price` | Initial price before discounts in Turkish lira. |
| `results[].is_buybox` | Indicates whether this seller is selected as the default buybox offer on the product page. |
| `results[].is_in_stock` | Indicates whether the seller has inventory available for immediate order. |
| `results[].is_free_shipping` | Indicates whether the seller provides shipping at no added cost. |
| `results[].rating_score` | Seller performance rating measured on a 10-point scale. |
| `results[].rank` | Ascending position of the offer based on total price. |

### Notes

- The url parameter accepts either a standard Trendyol product URL or just the numeric product ID.
- Results return all merchants in a single response; no pagination parameters are used.
- Setting the limit parameter caps the returned items to that number without fetching additional entries.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/product-offers.json`](../../../catalog/models/trendyol/product-offers.json) · Store page: https://www.sandbase.ai/model/trendyol/product-offers
