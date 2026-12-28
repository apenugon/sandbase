# Tokopedia Store Product Shelves API: pricing, parameters and code examples

`tokopedia/shop-showcases` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fshop-showcases#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List product shelves and showcases configured by a Tokopedia store using its domain, URL, or store ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-showcases#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fshop-showcases#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/shop-showcases", "shop": "xiaomi"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/shop-showcases', {'shop': 'xiaomi'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/shop-showcases", {
  "shop": "xiaomi"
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
	result, err := c.Run(ctx, "tokopedia/shop-showcases", sandbase.Params{
		"shop": "xiaomi",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/shop-showcases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the product showcases or shelves organized by a specific Tokopedia merchant. It supplies metadata including shelf names, shelf identifiers, display rankings, and direct URLs. A store domain, URL, or numeric store ID is required to fetch the records.

### Use cases

- Map out the category navigation and showcase structure used by competitor stores.
- Collect showcase identifiers to query products filtered by specific store shelves.
- Track discount and sold shelf product counts to monitor merchant promotional activity.
- Audit store merchandising layout and shelf rank order across merchant profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/shop-showcases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "xiaomi"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_showcases",
  "count": 37,
  "platform": "tokopedia",
  "results": [
    {
      "alias": "etalase",
      "collected_at": "2026-12-27T08:45:51+00:00",
      "id": "2",
      "name": "Semua Produk",
      "platform": "tokopedia",
      "rank": 1,
      "shop_id": "13518880",
      "url": "https://www.tokopedia.com/xiaomi",
      "use_ace": true
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of shelves returned for the store. |
| `results[].id` | The unique identifier of the showcase or shelf, used as showcase_id to filter store products. |
| `results[].name` | The public display title of the shelf. |
| `results[].alias` | The system label or category type assigned to the shelf. |
| `results[].rank` | The display sort order of the shelf within the store interface. |
| `results[].url` | The direct web link to view products on this specific shelf. |
| `results[].shop_id` | The numeric identifier of the merchant store. |
| `results[].product_count` | The number of items on the shelf, provided for discount and sold showcases. |

### Notes

- Accepts a store domain, a full store link, or a numeric store ID in the shop parameter.
- The limit parameter caps the returned array size without fetching further items.
- The product_count field only appears on specific system shelves, such as discount and sold listings.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/shop-showcases.json`](../../../catalog/models/tokopedia/shop-showcases.json) · Store page: https://www.sandbase.ai/model/tokopedia/shop-showcases
