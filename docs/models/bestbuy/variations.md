# Best Buy Variations API: pricing, parameters and code examples

`bestbuy/variations` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/best-buy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bestbuy%2Fvariations#inspect)

**Price:** about $0.01 per call · **Modes:** sync

List product variants and their attributes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bestbuy%2Fvariations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bestbuy%2Fvariations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/variations", "sku": "6507524"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/variations', {'sku': '6507524'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bestbuy/variations", {
  "sku": "6507524"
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
	result, err := c.Run(ctx, "bestbuy/variations", sandbase.Params{
		"sku": "6507524",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bestbuy/variations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string | yes | Pattern: ^[0-9]{6,8}$.  |

## Details

The Best Buy Variations API returns variant options, variation dimensions, and related SKUs for a specified product. It requires a single Best Buy product SKU formatted as a 6 to 8-digit numeric string. This endpoint provides variant linkages but does not include inventory levels or active prices.

### Use cases

- Discover alternative colors, sizes, or storage configurations linked to a target product.
- Map catalog relationships to organize individual SKUs into unified product families.
- Populate variant selection menus and attribute dropdowns on product detail pages.
- Collect child variant SKUs to batch query pricing and stock status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/variations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "6507524"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sku` | string | Yes | Pattern: ^[0-9]{6,8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "dimensions": [],
  "observed_at_ms": 1797150529348,
  "sku": "6507524",
  "variants": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | Two-letter ISO country code for the storefront market. |
| `dimensions` | List of variant attribute axes available for the product family, such as color or capacity. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the variation data was retrieved. |
| `sku` | The queried Best Buy product SKU identifier as a numeric string. |
| `variants` | List of individual product variant objects and their linked SKU identifiers. |

### Notes

- The `sku` input must match the pattern `^[0-9]{6,8}$`.
- Standalone products without alternative configurations return empty arrays for `dimensions` and `variants`.
- Live stock counts and costs must be fetched separately using [bestbuy/availability](/apis/bestbuy/availability) and [bestbuy/pricing](/apis/bestbuy/pricing).
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/variations.json`](../../../catalog/models/bestbuy/variations.json) · Store page: https://www.sandbase.ai/model/bestbuy/variations
