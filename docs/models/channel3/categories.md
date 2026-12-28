# Channel3 Categories API: pricing, parameters and code examples

`channel3/categories` · data API · Channel3 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/channel3.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=channel3%2Fcategories#inspect)

**Price:** $0 per run · **Modes:** async

List product categories page by page, optionally only the top-level ones.

## Pricing

- **$0 per run** (USD)
- Formula: `0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fcategories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fcategories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3/categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('channel3/categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("channel3/categories", {});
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
	result, err := c.Run(ctx, "channel3/categories", sandbase.Params{})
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

Same call via the path form: `POST /v1/api/channel3/categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | 1-indexed page number. Channel3 default: 1. range 1–9007199254740991 |
| `page_size` | integer |  | Items per page, 1-100. Channel3 default: 20. range 1–100 |
| `roots_only` | boolean |  | true = only top-level categories. Channel3 default: false.  |

## Details

List product categories page by page, optionally only the top-level ones.

---
Machine-readable: [`catalog/models/channel3/categories.json`](../../../catalog/models/channel3/categories.json) · Store page: https://www.sandbase.ai/model/channel3/categories
