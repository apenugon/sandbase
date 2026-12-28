# Channel3 Search API: pricing, parameters and code examples

`channel3/search` · data API · Channel3 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/channel3.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=channel3%2Fsearch#inspect)

**Price:** $0.007 per call · **Modes:** async

Search products across retailers by text or image URL, with offers and pagination.

## Pricing

- **$0.007 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

**Input combinations**

- Start with query or a public image_url. For the next page, pass next_page_token as page_token.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3/search", "query": "running shoes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('channel3/search', {'query': 'running shoes'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("channel3/search", {
  "query": "running shoes"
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
	result, err := c.Run(ctx, "channel3/search", sandbase.Params{
		"query": "running shoes",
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

Same call via the path form: `POST /v1/api/channel3/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` |  |  | Products per page, 1-30. Channel3 default: 20.  |
| `query` |  |  | Text search query. Provide query, image_url or page_token.  |
| `config` | object |  |   |
| `filters` | object |  |   |
| `image_url` |  |  |   |
| `page_token` |  |  | next_page_token from a previous search's output, to fetch the next page.  |

## Details

Search products across retailers by text or image URL, with offers and pagination.

---
Machine-readable: [`catalog/models/channel3/search.json`](../../../catalog/models/channel3/search.json) · Store page: https://www.sandbase.ai/model/channel3/search
