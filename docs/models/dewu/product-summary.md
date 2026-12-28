# Dewu Product Price Summary API: pricing, parameters and code examples

`dewu/product-summary` · data API · Dewu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dewu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dewu%2Fproduct-summary#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

Look up overall product price summaries for items on Dewu using an SPU identifier, product URL, or share link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dewu%2Fproduct-summary#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dewu%2Fproduct-summary#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dewu/product-summary", "url": "1361813"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dewu/product-summary', {'url': '1361813'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dewu/product-summary", {
  "url": "1361813"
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
	result, err := c.Run(ctx, "dewu/product-summary", sandbase.Params{
		"url": "1361813",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dewu/product-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | For product_summary, provide one positive numeric Dewu SPU, a supported Dewu product URL, or one dw4.co share link that safely resolves to a unique SPU. The result is a product-level summary and does not promise…  |

## Details

This endpoint returns high-level price summaries for items listed on Dewu. Queries require a single numeric SPU identifier, a full Dewu item link, or an official dw4.co share link. The output provides product-level pricing benchmarks rather than size-specific stock levels or individual SKU quotes.

### Use cases

- Track baseline resale pricing across popular sneaker and streetwear collections.
- Monitor broad item valuation changes over time for market research.
- Verify product listing prices from shared links within social commerce monitoring tools.
- Compare Dewu price thresholds against other regional secondary goods marketplaces.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dewu/product-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1361813"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | For product_summary, provide one positive numeric Dewu SPU, a supported Dewu product URL, or one dw4.co share link that safely resolves to a unique SPU. The result is a product-level summary and does not promise per-size price, stock, or buyability. |

### Notes

- The input accepts a positive numeric SPU identifier, a supported Dewu item page URL, or a single dw4.co share link.
- Resolving dw4.co links requires the destination to point to a single unique product SPU.
- Returned results provide aggregate product summaries and omit size-specific quotes, active inventory counts, and buyer availability.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dewu/product-summary.json`](../../../catalog/models/dewu/product-summary.json) · Store page: https://www.sandbase.ai/model/dewu/product-summary
