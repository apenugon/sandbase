# US Census Explore Variables API: pricing, parameters and code examples

`censusdata-xyz/explore-variables` · data API · US Census · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-census.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=censusdata-xyz%2Fexplore-variables#inspect)

**Price:** $0 per run · **Modes:** async

Discover which US Census variables exist for a topic keyword.

## Pricing

- **$0 per run** (USD)
- Formula: `0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=censusdata-xyz%2Fexplore-variables#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=censusdata-xyz%2Fexplore-variables#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "censusdata-xyz/explore-variables", "keyword": "income"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('censusdata-xyz/explore-variables', {'keyword': 'income'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("censusdata-xyz/explore-variables", {
  "keyword": "income"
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
	result, err := c.Run(ctx, "censusdata-xyz/explore-variables", sandbase.Params{
		"keyword": "income",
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

Same call via the path form: `POST /v1/api/censusdata-xyz/explore-variables` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | A topic keyword to search the Census variable catalog for (e.g. 'veterans', 'income', 'commute', 'broadband'). Returns matching variables, descriptions, and suggested natural-language queries.  |

## Details

Discover which US Census variables exist for a topic keyword.

---
Machine-readable: [`catalog/models/censusdata-xyz/explore-variables.json`](../../../catalog/models/censusdata-xyz/explore-variables.json) · Store page: https://www.sandbase.ai/model/censusdata-xyz/explore-variables
