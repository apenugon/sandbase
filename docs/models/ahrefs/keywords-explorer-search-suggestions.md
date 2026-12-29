# Ahrefs Keywords Explorer Search Suggestions API: pricing, parameters and code examples

`ahrefs/keywords-explorer-search-suggestions` · data API · Ahrefs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ahrefs.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ahrefs%2Fkeywords-explorer-search-suggestions#inspect)

**Price:** variable (reference: $0.00774) · **Modes:** async

Get autocomplete-style keyword suggestions for seeds, with volume and CPC.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00774**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ahrefs%2Fkeywords-explorer-search-suggestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ahrefs%2Fkeywords-explorer-search-suggestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ahrefs/keywords-explorer-search-suggestions", "country": "us", "keywords": ["coffee grinder"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ahrefs/keywords-explorer-search-suggestions', {'country': 'us', 'keywords': ['coffee grinder']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ahrefs/keywords-explorer-search-suggestions", {
  "country": "us",
  "keywords": [
    "coffee grinder"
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
	result, err := c.Run(ctx, "ahrefs/keywords-explorer-search-suggestions", sandbase.Params{
		"country": "us",
		"keywords": []any{"coffee grinder"},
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

Same call via the path form: `POST /v1/api/ahrefs/keywords-explorer-search-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Maximum number of rows to return (1-50, default 10). Each returned row is charged, so this caps the cost of one call. default `10`; range 1–50 |
| `where` | string |  | JSON filter expression (see the Ahrefs filter syntax docs). Filterable fields: keyword, volume, cpc.  |
| `country` | string | yes | Two-letter country code (ISO 3166-1 alpha-2), e.g. 'us'.  |
| `keywords` | array | yes | Keywords to analyze (up to 100). Each returned keyword is one charged row.  |
| `order_by` | string |  | Sort order: 'field' or 'field:desc', comma-separated. Sortable fields: keyword, volume, cpc.  |

## Details

Get autocomplete-style keyword suggestions for seeds, with volume and CPC.

### Pricing

- Inspect reference unit price: $0.00774 USD per result.
- Final settlement uses the provider-reported actual cost after strict validation; the reference price is not used to infer the final charge.

---
Machine-readable: [`catalog/models/ahrefs/keywords-explorer-search-suggestions.json`](../../../catalog/models/ahrefs/keywords-explorer-search-suggestions.json) · Store page: https://www.sandbase.ai/model/ahrefs/keywords-explorer-search-suggestions
