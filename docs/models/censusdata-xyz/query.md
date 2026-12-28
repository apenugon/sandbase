# US Census Query API: pricing, parameters and code examples

`censusdata-xyz/query` · data API · US Census · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-census.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=censusdata-xyz%2Fquery#inspect)

**Price:** $0.01 per call · **Modes:** async

Ask any US Census question in plain English for a state, county, city, metro area, or ZIP code.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=censusdata-xyz%2Fquery#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=censusdata-xyz%2Fquery#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "censusdata-xyz/query", "q": "median household income in Austin, Texas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('censusdata-xyz/query', {'q': 'median household income in Austin, Texas'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("censusdata-xyz/query", {
  "q": "median household income in Austin, Texas"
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
	result, err := c.Run(ctx, "censusdata-xyz/query", sandbase.Params{
		"q": "median household income in Austin, Texas",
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

Same call via the path form: `POST /v1/api/censusdata-xyz/query` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | A natural-language US Census question. Specify the indicators, geographies (states, counties, cities/places, or ZIP codes), and years of interest in plain English. Examples: 'What is the poverty rate in Chicago, IL?';…  |

## Details

Ask any US Census question in plain English for a state, county, city, metro area, or ZIP code.

---
Machine-readable: [`catalog/models/censusdata-xyz/query.json`](../../../catalog/models/censusdata-xyz/query.json) · Store page: https://www.sandbase.ai/model/censusdata-xyz/query
