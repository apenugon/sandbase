# Opoint Search Headlines API: pricing, parameters and code examples

`opoint/search-headlines` · data API · Opoint · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/opoint.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=opoint%2Fsearch-headlines#inspect)

**Price:** $0.06 per call · **Modes:** async

Search global news and return headlines only, without article text.

## Pricing

- **$0.06 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=opoint%2Fsearch-headlines#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=opoint%2Fsearch-headlines#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opoint/search-headlines", "searchterm": "electric vehicles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('opoint/search-headlines', {'searchterm': 'electric vehicles'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("opoint/search-headlines", {
  "searchterm": "electric vehicles"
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
	result, err := c.Run(ctx, "opoint/search-headlines", sandbase.Params{
		"searchterm": "electric vehicles",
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

Same call via the path form: `POST /v1/api/opoint/search-headlines` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `params` | object |  |   |
| `searchterm` | string | yes | Opoint search expression: keywords and 'quoted phrases', section prefixes (header:, summary:, body:, author:, url:), wildcards (spot*), proximity ('Trump Biden'~5), boolean AND / OR / ANDNOT, and filter ids from…  |

## Details

Search global news and return headlines only, without article text.

---
Machine-readable: [`catalog/models/opoint/search-headlines.json`](../../../catalog/models/opoint/search-headlines.json) · Store page: https://www.sandbase.ai/model/opoint/search-headlines
