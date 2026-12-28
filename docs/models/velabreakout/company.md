# Vela Breakout Company API: pricing, parameters and code examples

`velabreakout/company` · data API · Vela Breakout · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vela-breakout.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=velabreakout%2Fcompany#inspect)

**Price:** $0.01 per call · **Modes:** async

Get every measured growth signal for one company by name or web domain.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=velabreakout%2Fcompany#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=velabreakout%2Fcompany#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "velabreakout/company", "name_or_domain": "supabase.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('velabreakout/company', {'name_or_domain': 'supabase.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("velabreakout/company", {
  "name_or_domain": "supabase.com"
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
	result, err := c.Run(ctx, "velabreakout/company", sandbase.Params{
		"name_or_domain": "supabase.com",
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

Same call via the path form: `POST /v1/api/velabreakout/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name_or_domain` | string | yes | The company's name (e.g. 'Supabase') or web domain (e.g. 'supabase.com'), 2-120 characters. A domain is the surest match.  |

## Details

Get every measured growth signal for one company by name or web domain.

---
Machine-readable: [`catalog/models/velabreakout/company.json`](../../../catalog/models/velabreakout/company.json) · Store page: https://www.sandbase.ai/model/velabreakout/company
