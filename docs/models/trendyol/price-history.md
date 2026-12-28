# Trendyol Daily Price History API: pricing, parameters and code examples

`trendyol/price-history` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fprice-history#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get daily historical listed prices and discount window statistics for a Trendyol product by link or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fprice-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fprice-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/price-history", "url": "1180737858"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/price-history', {'url': '1180737858'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/price-history", {
  "url": "1180737858"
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
	result, err := c.Run(ctx, "trendyol/price-history", sandbase.Params{
		"url": "1180737858",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/price-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `listing_id` | string |  | Another seller's offer: the 32-character listing_id on a product_offers row. Leave it out for the seller the product page shows by default.  |

## Details

This endpoint returns daily historical prices across an 11-, 15-, or 31-day promotional tracking window for a Trendyol item. It requires a product URL or numeric product ID, with an optional merchant listing identifier to view alternative offers. Each record reports the daily catalog price along with minimum, maximum, and latest price benchmarks.

### Use cases

- Track short-term discount cycles and price fluctuations across recent weeks.
- Verify the accuracy of lowest-price promotional badges displayed on product pages.
- Compare daily pricing trends between default featured sellers and competitor listings.
- Detect automated price changes to time product acquisitions effectively.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/price-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1180737858"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Trendyol product link such as https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417, or the product number alone. Other forms are rejected before any charge. |
| `listing_id` | string | No | Another seller's offer: the 32-character listing_id on a product_offers row. Leave it out for the seller the product page shows by default. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "price_history",
  "count": 15,
  "platform": "trendyol",
  "results": [
    {
      "change_percent": -10.71,
      "collected_at": "2026-12-27T08:46:15+00:00",
      "currency": "TRY",
      "date": "2026-12-13",
      "days_count": 15,
      "latest_price": 3876.75,
      "listing_id": "f15bebc0ad64ff7f87b9085698753b6b",
      "max_price": 4341.96,
      "min_price": 3876.75,
      "platform": "trendyol",
      "price": 4341.96,
      "product_id": "1180737858",
      "product_title": "Kadın Ayarlanabilir Yazılı Deri Fermuar Kapama Siyah Çanta",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of daily price entries included in the response. |
| `results[].date` | The calendar date for the recorded price. |
| `results[].price` | The listed product price in Turkish lira on that date, excluding voucher and cart deductions. |
| `results[].min_price` | The lowest listed price recorded during the tracking window. |
| `results[].max_price` | The highest listed price recorded during the tracking window. |
| `results[].latest_price` | The most recent listed price for the item. |
| `results[].change_percent` | The percentage change in price across the tracking window. |
| `results[].days_count` | The total number of days comprising the promotional history window. |

### Notes

- Accepts either a standard Trendyol product URL or the standalone numeric product identifier.
- Only products currently offered below their crossed-out reference price provide a history; items without an active discount return an empty array.
- No pagination is available; the limit parameter truncates the output array without altering the underlying window.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/price-history.json`](../../../catalog/models/trendyol/price-history.json) · Store page: https://www.sandbase.ai/model/trendyol/price-history
