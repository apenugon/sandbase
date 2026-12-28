# Opoint Search By Ids API: pricing, parameters and code examples

`opoint/search-by-ids` · data API · Opoint · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/opoint.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=opoint%2Fsearch-by-ids#inspect)

**Price:** $0.06 per call · **Modes:** async

Fetch specific articles by their site and article id pairs.

## Pricing

- **$0.06 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=opoint%2Fsearch-by-ids#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=opoint%2Fsearch-by-ids#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace the example numbers with actual IDs. Keep them as JSON integers without quotes.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opoint/search-by-ids", "params": {"articles": [{"id_site": 1, "id_article": 1}]}}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('opoint/search-by-ids', {'params': {'articles': [{'id_site': 1, 'id_article': 1}]}})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("opoint/search-by-ids", {
  "params": {
    "articles": [
      {
        "id_site": 1,
        "id_article": 1
      }
    ]
  }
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
	result, err := c.Run(ctx, "opoint/search-by-ids", sandbase.Params{
		"params": map[string]any{
			"articles": []any{map[string]any{
				"id_site": 1,
				"id_article": 1,
			}},
		},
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

Same call via the path form: `POST /v1/api/opoint/search-by-ids` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `params` | object | yes |   |

## Details

Fetch specific articles by their site and article id pairs.

---
Machine-readable: [`catalog/models/opoint/search-by-ids.json`](../../../catalog/models/opoint/search-by-ids.json) · Store page: https://www.sandbase.ai/model/opoint/search-by-ids
