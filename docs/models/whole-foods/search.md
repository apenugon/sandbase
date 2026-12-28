# Whole Foods Search API: pricing, parameters and code examples

`whole-foods/search` · data API · Whole Foods Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/whole-foods-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=whole-foods%2Fsearch#inspect)

**Price:** $0.00015 per call · **Modes:** async

Search Whole Foods Market grocery products by keyword with name, brand, price, size and product URL, optionally for a store.

## Pricing

- **$0.00015 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=whole-foods%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=whole-foods%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "whole-foods/search", "query": "milk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('whole-foods/search', {'query': 'milk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("whole-foods/search", {
  "query": "milk"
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
	result, err := c.Run(ctx, "whole-foods/search", sandbase.Params{
		"query": "milk",
	})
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

Same call via the path form: `POST /v1/api/whole-foods/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | One-based result page. range 1–100 |
| `query` | string | yes | Product keywords to search for.  |
| `timeout` | number |  | Seconds the data source may spend before giving up (max 50, default 50). A timed-out call is not billed. default `50`; range –50 |
| `store_id` | string |  | Retailer's store ID. Selects the store catalog, pricing or availability where the retailer exposes it.  |

## Details

Search Whole Foods Market grocery products by keyword with name, brand, price, size and product URL, optionally for a store.

---
Machine-readable: [`catalog/models/whole-foods/search.json`](../../../catalog/models/whole-foods/search.json) · Store page: https://www.sandbase.ai/model/whole-foods/search
