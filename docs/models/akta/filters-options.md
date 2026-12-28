# Akta Filters Options API: pricing, parameters and code examples

`akta/filters-options` · data API · Akta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/akta.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=akta%2Ffilters-options#inspect)

**Price:** $0 per run · **Modes:** async

Get the allowed values for company list filter keys. Free.

## Pricing

- **$0 per run** (USD)
- Formula: `0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=akta%2Ffilters-options#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=akta%2Ffilters-options#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "akta/filters-options", "dropdowns": [{"dropdown_type": "firmographic.company_type"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('akta/filters-options', {'dropdowns': [{'dropdown_type': 'firmographic.company_type'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("akta/filters-options", {
  "dropdowns": [
    {
      "dropdown_type": "firmographic.company_type"
    }
  ]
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
	result, err := c.Run(ctx, "akta/filters-options", sandbase.Params{
		"dropdowns": []any{map[string]any{
			"dropdown_type": "firmographic.company_type",
		}},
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

Same call via the path form: `POST /v1/api/akta/filters-options` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dropdowns` | array | yes | Filter keys to look up values for.  |

## Details

Get the allowed values for company list filter keys. Free.

---
Machine-readable: [`catalog/models/akta/filters-options.json`](../../../catalog/models/akta/filters-options.json) · Store page: https://www.sandbase.ai/model/akta/filters-options
