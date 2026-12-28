# Finviz Insider Trading API: pricing, parameters and code examples

`finviz/insider-trading` · data API · Finviz · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/finviz.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=finviz%2Finsider-trading#inspect)

**Price:** $0.01 per call · **Modes:** async

List recent insider transactions in US stocks from Finviz with insider, relationship, transaction type, shares, price and value, filtered by minimum value.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=finviz%2Finsider-trading#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=finviz%2Finsider-trading#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "finviz/insider-trading"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('finviz/insider-trading', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("finviz/insider-trading", {});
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
	result, err := c.Run(ctx, "finviz/insider-trading", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/finviz/insider-trading` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `min_value` | integer |  | Minimum transaction value in USD. Transactions with Value ($) below this threshold are excluded from results. range -9007199254740991–9007199254740991 |

## Details

List recent insider transactions in US stocks from Finviz with insider, relationship, transaction type, shares, price and value, filtered by minimum value.

---
Machine-readable: [`catalog/models/finviz/insider-trading.json`](../../../catalog/models/finviz/insider-trading.json) · Store page: https://www.sandbase.ai/model/finviz/insider-trading
