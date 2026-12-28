# OLX Brazil Product Details API: pricing, parameters and code examples

`olx/product-detail` · data API · OLX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/olx.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=olx%2Fproduct-detail#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Retrieve product attributes and availability status for a specific OLX Brazil classified listing using its page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=olx%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=olx%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "olx/product-detail", "url": "https://go.olx.com.br/grande-goiania-e-anapolis/celulares/iphone-15-pro-max-white-titanium-1331424006"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('olx/product-detail', {'url': 'https://go.olx.com.br/grande-goiania-e-anapolis/celulares/iphone-15-pro-max-white-titanium-1331424006'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("olx/product-detail", {
  "url": "https://go.olx.com.br/grande-goiania-e-anapolis/celulares/iphone-15-pro-max-white-titanium-1331424006"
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
	result, err := c.Run(ctx, "olx/product-detail", sandbase.Params{
		"url": "https://go.olx.com.br/grande-goiania-e-anapolis/celulares/iphone-15-pro-max-white-titanium-1331424006",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/olx/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | OLX Brazil listing link, ending in the listing number, such as https://sp.olx.com.br/sao-paulo-e-regiao/celulares/iphone-15-128gb-1234567890.  |

## Details

This API retrieves product information from OLX Brazil for a specified item URL. It extracts listing attributes when active or returns status information if the item is no longer accessible. Requests require the complete listing link ending with the numerical ad identifier.

### Use cases

- Verify whether a specific secondhand item is still active on OLX Brazil.
- Collect item specifications and pricing data from targeted classified ads.
- Track historical price points for used consumer electronics over time.
- Monitor listing availability across regional classified categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/olx/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://go.olx.com.br/grande-goiania-e-anapolis/celulares/iphone-15-pro-max-white-titanium-1331424006"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | OLX Brazil listing link, ending in the listing number, such as https://sp.olx.com.br/sao-paulo-e-regiao/celulares/iphone-15-128gb-1234567890. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "empty_reason": {
    "code": "item_not_found",
    "message": "This product is no longer available; it was taken down or deleted."
  },
  "platform": "olx",
  "refund": {
    "credits": 86,
    "status": "succeeded"
  },
  "results": {}
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action executed by the endpoint, such as product_detail. |
| `platform` | The marketplace platform identifier. |
| `empty_reason` | Details explaining why the query returned no item data. |
| `empty_reason.code` | A short machine-readable status code indicating why the item is missing, such as item_not_found. |
| `empty_reason.message` | A descriptive message explaining why the listing is unavailable. |
| `refund` | Information about credit adjustments when an item cannot be retrieved. |
| `refund.credits` | The number of usage credits returned for the query. |
| `refund.status` | The completion status of the credit refund. |
| `results` | The object containing product details, which remains empty when an item is unavailable. |

### Notes

- The url input must be a full OLX Brazil listing link ending in the unique listing number.
- When a listing is unavailable or has expired, results returns an empty object and empty_reason indicates item_not_found.
- Credits are automatically returned if the target listing cannot be located.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/olx/product-detail.json`](../../../catalog/models/olx/product-detail.json) · Store page: https://www.sandbase.ai/model/olx/product-detail
