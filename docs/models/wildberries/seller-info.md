# Wildberries Seller Profile API: pricing, parameters and code examples

`wildberries/seller-info` · data API · Wildberries · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wildberries.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wildberries%2Fseller-info#inspect)

**Price:** $0.00275 per run in this example (actual price may vary) · **Modes:** sync

Look up a Wildberries merchant's legal name, trademark, and store link using their seller ID or storefront URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00275 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00275)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Fseller-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Fseller-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wildberries/seller-info", "seller_id": "1197867"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wildberries/seller-info', {'seller_id': '1197867'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wildberries/seller-info", {
  "seller_id": "1197867"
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
	result, err := c.Run(ctx, "wildberries/seller-info", sandbase.Params{
		"seller_id": "1197867",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wildberries/seller-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seller_id` | string | yes | Seller number, returned by product_detail, or the seller's wildberries.ru shop link.  |

## Details

This endpoint returns profile details for a merchant on Wildberries, including their legal entity name, brand trademark, and direct storefront link. Requests require a numeric seller ID or a wildberries.ru seller URL.

### Use cases

- Verify the registered legal business entity behind a Wildberries storefront.
- Identify the brand trademark associated with a specific merchant ID.
- Obtain the direct web address to a seller's storefront from product listing data.
- Confirm merchant entity details for vendor due diligence and brand monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wildberries/seller-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "1197867"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | Seller number, returned by product_detail, or the seller's wildberries.ru shop link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_info",
  "platform": "wildberries",
  "results": {
    "name": "ИП Максименко В. С.",
    "platform": "wildberries",
    "seller_id": "1197867",
    "trademark": "Wellura",
    "url": "https://www.wildberries.ru/seller/1197867"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the query action executed. |
| `platform` | E-commerce platform name. |
| `results.name` | Registered legal business name of the merchant. |
| `results.platform` | Platform name associated with the returned merchant record. |
| `results.seller_id` | Unique numeric identifier for the merchant. |
| `results.trademark` | Commercial brand name or trademark registered by the seller. |
| `results.url` | Direct URL to the merchant's Wildberries storefront. |

### Notes

- Accepts either a raw numeric seller ID or a complete wildberries.ru seller shop link in the seller_id parameter.
- Returns information for one seller per request.
- The seller ID can be retrieved from product detail responses.

### Pricing

$0.00275 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wildberries/seller-info.json`](../../../catalog/models/wildberries/seller-info.json) · Store page: https://www.sandbase.ai/model/wildberries/seller-info
