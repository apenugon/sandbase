# Eastmoney Filter Conditions Fundamentals API: pricing, parameters and code examples

`eastmoney/filter-conditions-fundamentals` · data API · Eastmoney · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eastmoney.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eastmoney%2Ffilter-conditions-fundamentals#inspect)

**Price:** $0.03 per call · **Modes:** sync

Get filter conditions related to fundamentals: valuation (PE, PB), per-share metrics (EPS, BPS), profitability (ROE, net profit), revenue growth, and dividend indicators.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eastmoney%2Ffilter-conditions-fundamentals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eastmoney%2Ffilter-conditions-fundamentals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eastmoney/filter-conditions-fundamentals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eastmoney/filter-conditions-fundamentals', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eastmoney/filter-conditions-fundamentals", {});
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
	result, err := c.Run(ctx, "eastmoney/filter-conditions-fundamentals", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eastmoney/filter-conditions-fundamentals` with the body above minus `model`.

## Details

Get filter conditions related to fundamentals: valuation (PE, PB), per-share metrics (EPS, BPS), profitability (ROE, net profit), revenue growth, and dividend indicators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "eastmoney/filter-conditions-fundamentals"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eastmoney/filter-conditions-fundamentals.json`](../../../catalog/models/eastmoney/filter-conditions-fundamentals.json) · Store page: https://www.sandbase.ai/model/eastmoney/filter-conditions-fundamentals
