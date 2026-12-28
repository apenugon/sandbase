# AliExpress Store Details and Ratings API: pricing, parameters and code examples

`aliexpress/shop-info` · data API · AliExpress · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/aliexpress.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=aliexpress%2Fshop-info#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up store profile metadata, merchant identifiers, and performance ratings using an AliExpress store ID or store URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fshop-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=aliexpress%2Fshop-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aliexpress/shop-info", "store_id": "1102790104"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('aliexpress/shop-info', {'store_id': '1102790104'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("aliexpress/shop-info", {
  "store_id": "1102790104"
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
	result, err := c.Run(ctx, "aliexpress/shop-info", sandbase.Params{
		"store_id": "1102790104",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/aliexpress/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `store_id` | string | yes | A numeric AliExpress store ID such as 1102790104 (the store_id of a product; the store's internal ID also works), or an aliexpress.com/store/<id> link.  |

## Details

This endpoint returns store information and customer evaluation scores for a specified merchant on AliExpress. It provides performance metrics including item description accuracy, customer service quality, and delivery speed ratings. The query requires a numeric store ID or a full store page URL.

### Use cases

- Evaluate seller reputation before placing wholesale orders with a merchant.
- Monitor competitor storefront ratings and customer satisfaction scores over time.
- Verify store authenticity and match internal store IDs across marketplace catalogs.
- Benchmark fulfillment reliability by tracking delivery ratings across multiple vendors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/aliexpress/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"store_id": "1102790104"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `store_id` | string | Yes | A numeric AliExpress store ID such as 1102790104 (the store_id of a product; the store's internal ID also works), or an aliexpress.com/store/<id> link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "aliexpress",
  "results": {
    "delivery_rating": 4.7,
    "internal_store_id": "1102784155",
    "item_as_described_rating": 4.5,
    "platform": "aliexpress",
    "rating_count": 6260,
    "seller_id": "2673121412",
    "seller_service_rating": 4.6,
    "store_id": "1102790104",
    "store_name": "FEIWIMI Store",
    "url": "https://www.aliexpress.com/store/1102790104"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.store_id` | The standard numeric identifier for the storefront. |
| `results.store_name` | The public display name of the AliExpress store. |
| `results.url` | The web address pointing directly to the store page. |
| `results.rating_count` | The total number of users who evaluated the store. |
| `results.item_as_described_rating` | The score out of 5.0 assessing how accurately items match their descriptions. |
| `results.seller_service_rating` | The score out of 5.0 assessing seller communication and service quality. |
| `results.delivery_rating` | The score out of 5.0 assessing shipping speed and delivery performance. |
| `results.seller_id` | The unique account identifier of the merchant who operates the store. |
| `results.internal_store_id` | The internal platform identifier assigned to the store. |

### Notes

- The store_id input accepts a standard numeric store ID, an internal store ID, or a complete aliexpress.com/store link.
- Performance scores are measured on a scale of 1.0 to 5.0 with one decimal place.
- Stores that have not received any customer ratings return null for rating_count and all three rating metrics.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/aliexpress/shop-info.json`](../../../catalog/models/aliexpress/shop-info.json) · Store page: https://www.sandbase.ai/model/aliexpress/shop-info
