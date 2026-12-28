# Shopee Flash Sales API: pricing, parameters and code examples

`shopee/flash-sales` · data API · Shopee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shopee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shopee%2Fflash-sales#inspect)

**Price:** $0.025397 per run in this example (actual price may vary) · **Modes:** sync

List flash sale products displayed on the home page of a regional Shopee store. Takes an optional country code and an optional session identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025397 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025397)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fflash-sales#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shopee%2Fflash-sales#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopee/flash-sales"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopee/flash-sales', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shopee/flash-sales", {});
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
	result, err := c.Run(ctx, "shopee/flash-sales", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shopee/flash-sales` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Shopee store whose flash sale you want: tw, vn, sg (default), my, ph, th, id, br or mx, upper or lower case.  |
| `session_id_param` | string |  | Which flash sale to read: the id of one of the sessions in the rows. Leave it out for the one running now. A session Shopee no longer lists returns an empty result, and IDs are not shared between stores.  |

## Details

This endpoint retrieves up to 16 flash sale items featured on a Shopee regional storefront. It accepts an optional country code to choose the regional market and an optional session ID to inspect a specific time slot. Responses include product pricing, discount rates, all-time sales, and a schedule of active and upcoming sessions.

### Use cases

- Track competitor promotional pricing and discount rates during scheduled flash campaigns.
- Monitor inventory status and stock availability for featured deal items during active sessions.
- Inspect upcoming flash sale schedules across different regional Shopee storefronts.
- Evaluate all-time sales volumes for items selected for front-page promotional placement.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopee/flash-sales" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Shopee store whose flash sale you want: tw, vn, sg (default), my, ph, th, id, br or mx, upper or lower case. |
| `session_id_param` | string | No | Which flash sale to read: the id of one of the sessions in the rows. Leave it out for the one running now. A session Shopee no longer lists returns an empty result, and IDs are not shared between stores. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "flash_sales",
  "count": 16,
  "platform": "shopee",
  "results": [
    {
      "category_id": "101237",
      "category_ids": [
        "100636"
      ],
      "collected_at": "2026-12-27T14:55:07+00:00",
      "country": "sg",
      "currency": "SGD",
      "discount": "34%",
      "discount_pct": 34,
      "ended_at": "2026-12-27T16:00:00+00:00",
      "image_url": "https://down-sg.img.susercontent.com/file/my-11134207-820lg-mmgwzidfoe0z22",
      "image_urls": [
        "https://down-sg.img.susercontent.com/file/my-11134207-820lg-mmgwzidfoe0z22"
      ],
      "in_stock": true,
      "is_official_shop": false,
      "item_id": 45111218339,
      "name": "Disposable Kitchen Sink Filter Bag Net Anti Blocking Drain Strainer Net for Food Waste Mesh Strainer",
      "original_price": 2.06,
      "platform": "shopee",
      "price": 1.35,
      "rating": 4.86,
      "rating_count": 155,
      "rating_scale": 5,
      "session_id": "536875861422261",
      "sessions": [
        {
          "end_at": "2026-12-27T16:00:00+00:00",
          "id": "536875861422261",
          "is_ongoing": true,
          "name": "27 Dec 22:00 - 23:59",
          "start_at": "2026-12-27T14:00:00+00:00"
        }
      ],
      "shop_id": 1839109238,
      "sold_count": 322,
      "started_at": "2026-12-27T14:00:00+00:00",
      "url": "https://shopee.sg/product/1839109238/45111218339"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].item_id` | Unique numerical identifier of the product on Shopee. |
| `results[].name` | Title of the featured product. |
| `results[].price` | Promotional price of the item during the flash sale. |
| `results[].original_price` | Standard price of the item before the promotional discount. |
| `results[].discount_pct` | Percentage reduction applied to the product price. |
| `results[].sold_count` | All-time unit sales count for the product across the platform. |
| `results[].sessions[].id` | Unique identifier for an available flash sale time slot. |
| `results[].sessions[].is_ongoing` | Indicates whether the flash sale session is currently active. |

### Notes

- Supported country values are tw, vn, sg, my, ph, th, id, br, and mx, defaulting to sg when omitted.
- Results return up to 16 home page items rather than the entire inventory of a session.
- The price field may be missing for products in upcoming sessions that have not started.
- Providing a session ID that is no longer listed on Shopee returns an empty results list.

### Pricing

$0.025397 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopee/flash-sales.json`](../../../catalog/models/shopee/flash-sales.json) · Store page: https://www.sandbase.ai/model/shopee/flash-sales
