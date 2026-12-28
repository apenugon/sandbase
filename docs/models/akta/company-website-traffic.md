# Akta Company Website Traffic API: pricing, parameters and code examples

`akta/company-website-traffic` · data API · Akta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/akta.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=akta%2Fcompany-website-traffic#inspect)

**Price:** $0.075 per call · **Modes:** async

Get a company website's monthly visits, engagement and traffic sources.

## Pricing

- **$0.075 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=akta%2Fcompany-website-traffic#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=akta%2Fcompany-website-traffic#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "akta/company-website-traffic", "company": "https://canva.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('akta/company-website-traffic', {'company': 'https://canva.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("akta/company-website-traffic", {
  "company": "https://canva.com"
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
	result, err := c.Run(ctx, "akta/company-website-traffic", sandbase.Params{
		"company": "https://canva.com",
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

Same call via the path form: `POST /v1/api/akta/company-website-traffic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company` | string | yes | Company website (e.g. 'https://canva.com') or the company uuid returned by the akta Company Search endpoint. A bare company name is NOT accepted here — resolve it via company-search first.  |

## Details

Get a company website's monthly visits, engagement and traffic sources.

---
Machine-readable: [`catalog/models/akta/company-website-traffic.json`](../../../catalog/models/akta/company-website-traffic.json) · Store page: https://www.sandbase.ai/model/akta/company-website-traffic
