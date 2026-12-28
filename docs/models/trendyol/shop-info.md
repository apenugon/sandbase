# Trendyol Store Profile Details API: pricing, parameters and code examples

`trendyol/shop-info` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Fshop-info#inspect)

**Price:** $0.006583 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile information for a Trendyol merchant using a store ID or store URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/shop-info", "shop": "968"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/shop-info', {'shop': '968'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/shop-info", {
  "shop": "968"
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
	result, err := c.Run(ctx, "trendyol/shop-info", sandbase.Params{
		"shop": "968",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>.  |

## Details

This endpoint returns merchant profile data from Trendyol, including registered company names, seller scores, verification status, and catalog counts. Queries require either a numeric store identifier or a direct store link.

### Use cases

- Verify the registered legal entity behind a Trendyol storefront.
- Monitor merchant rating scores and category ranking badges.
- Track inventory catalog counts across domestic and international storefronts.
- Check seller verification status before establishing supplier partnerships.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "968"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store number such as 968 (the shop_id on rows), or a store link with -m-<number> or mid=<number>. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "trendyol",
  "results": {
    "collected_at": "2026-12-27T08:46:06+00:00",
    "created_at": "2024-07-08T11:09:00+00:00",
    "international_product_count": 100000,
    "is_verified": true,
    "logo_url": "https://cdn.dsmcdn.com/seller-store/uploads/968/6a36a2f2-e8a1-423b-b804-17cb4835fc8e.jpeg",
    "official_name": "DSM GRUP DANIŞMANLIK İLETİŞİM VE SATIŞ TİCARET ANONİM ŞİRKETİ",
    "platform": "trendyol",
    "product_count": 28691,
    "profile_url": "https://www.trendyol.sa/en/store/profile/trendyol-m-968",
    "ranking_label": "Accessories Category – Best-selling Store",
    "rating_score": 9.7,
    "shop_id": "968",
    "shop_name": "Trendyol",
    "shop_url": "https://www.trendyol.com/sr?mid=968",
    "storefront_code": "SA",
    "updated_at": "2026-11-20T11:13:32+00:00"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.shop_name` | The public merchant display name on the platform. |
| `results.official_name` | The legal company name registered for the merchant entity. |
| `results.rating_score` | The merchant performance score measured out of 10. |
| `results.product_count` | The total number of items listed on the domestic store. |
| `results.is_verified` | True if Trendyol has verified the merchant account. |
| `results.ranking_label` | The category ranking or performance badge assigned to the store. |
| `results.shop_id` | The unique numeric identifier for the store. |
| `results.logo_url` | The hosted image link for the merchant logo. |

### Notes

- The shop parameter accepts either raw numeric IDs or store URLs containing -m-<number> or mid=<number>.
- Data points not displayed publicly by the platform are omitted from the results object.
- Store performance scores use a scale ranging up to 10 points.

### Pricing

$0.006583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/shop-info.json`](../../../catalog/models/trendyol/shop-info.json) · Store page: https://www.sandbase.ai/model/trendyol/shop-info
