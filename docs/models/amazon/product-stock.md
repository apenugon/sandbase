# Amazon Product Stock API: pricing, parameters and code examples

`amazon/product-stock` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fproduct-stock#inspect)

**Price:** $0.008396 per run in this example (actual price may vary) · **Modes:** sync

Look up current Buy Box inventory levels for an Amazon item using its product link or ASIN.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fproduct-stock#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fproduct-stock#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/product-stock", "url": "https://www.amazon.com/dp/B0HDB173YV"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/product-stock', {'url': 'https://www.amazon.com/dp/B0HDB173YV'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/product-stock", {
  "url": "https://www.amazon.com/dp/B0HDB173YV"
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
	result, err := c.Run(ctx, "amazon/product-stock", sandbase.Params{
		"url": "https://www.amazon.com/dp/B0HDB173YV",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/product-stock` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A product link from any of 21 Amazon stores (amazon.com, amazon.ca, amazon.com.mx, amazon.com.br, amazon.in, amazon.co.jp, amazon.com.au, amazon.de, amazon.es, amazon.co.uk, amazon.fr, amazon.it, amazon.nl, amazon.ae,…  |
| `domain` | string |  | The Amazon store to use when url is only an ASIN, written as in url, such as amazon.co.uk. Defaults to amazon.com. Supported sites: amazon.com, amazon.ca, amazon.com.mx, amazon.com.br, amazon.in, amazon.co.jp,…  |

## Details

This endpoint retrieves inventory counts and order limits for the default Buy Box offer on an Amazon listing. You provide a product URL from one of 21 regional Amazon stores or a 10-character ASIN paired with an optional domain. When exact inventory cannot be confirmed, it provides minimum available counts or quantity caps.

### Use cases

- Track competitor inventory changes over time to estimate sales velocity.
- Monitor inventory depletion on critical items to trigger automated restocking alerts.
- Detect when listings run out of stock or lose their Add to Cart button.
- Check order quantity limits enforced by sellers on specific listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/product-stock" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.amazon.com/dp/B0HDB173YV"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A product link from any of 21 Amazon stores (amazon.com, amazon.ca, amazon.com.mx, amazon.com.br, amazon.in, amazon.co.jp, amazon.com.au, amazon.de, amazon.es, amazon.co.uk, amazon.fr, amazon.it, amazon.nl, amazon.ae, amazon.sg, amazon.se, amazon.pl, amazon.com.be, amazon.com.tr, amazon.sa, amazon.ie; www. is optional), or a 10-character ASIN on its own, in which case domain picks the store. A link from another store, such as amazon.eg, is rejected with 422. |
| `domain` | string | No | The Amazon store to use when url is only an ASIN, written as in url, such as amazon.co.uk. Defaults to amazon.com. Supported sites: amazon.com, amazon.ca, amazon.com.mx, amazon.com.br, amazon.in, amazon.co.jp, amazon.com.au, amazon.de, amazon.es, amazon.co.uk, amazon.fr, amazon.it, amazon.nl, amazon.ae, amazon.sg, amazon.se, amazon.pl, amazon.com.be, amazon.com.tr, amazon.sa, amazon.ie. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_stock",
  "platform": "amazon",
  "results": {
    "asin": "B0HDB173YV",
    "collected_at": "2026-12-27T14:47:00+00:00",
    "is_purchase_limited": false,
    "platform": "amazon",
    "stock_at_least": null,
    "stock_count": 8
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Type of query executed. |
| `platform` | Top-level source platform identifier. |
| `results.asin` | The 10-character Amazon Standard Identification Number. |
| `results.collected_at` | Timestamp when the inventory data was retrieved in ISO 8601 format. |
| `results.is_purchase_limited` | Flag indicating whether the seller enforces an order quantity cap per customer. |
| `results.stock_at_least` | Minimum confirmed inventory count when exact stock cannot be fully determined. |
| `results.stock_count` | Exact inventory units available from the default Buy Box seller. |

### Notes

- Accepts full product URLs from 21 supported Amazon domains or a 10-character ASIN alongside a domain parameter.
- Values represent only the default Buy Box offer and exclude inventory counts from secondary merchants.
- Stock fields return null when a listing does not display an Add to Cart button.

### Pricing

$0.008396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/product-stock.json`](../../../catalog/models/amazon/product-stock.json) · Store page: https://www.sandbase.ai/model/amazon/product-stock
