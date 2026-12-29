# Ahrefs Site Explorer Organic Competitors API: pricing, parameters and code examples

`ahrefs/site-explorer-organic-competitors` · data API · Ahrefs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ahrefs.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ahrefs%2Fsite-explorer-organic-competitors#inspect)

**Price:** variable (reference: $0.00903) · **Modes:** async

Find domains competing with a target in organic search, with keyword overlap.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00903**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ahrefs%2Fsite-explorer-organic-competitors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ahrefs%2Fsite-explorer-organic-competitors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ahrefs/site-explorer-organic-competitors", "country": "us", "date": "2026-11-01", "target": "ahrefs.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ahrefs/site-explorer-organic-competitors', {'country': 'us', 'date': '2026-11-01', 'target': 'ahrefs.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ahrefs/site-explorer-organic-competitors", {
  "country": "us",
  "date": "2026-11-01",
  "target": "ahrefs.com"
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
	result, err := c.Run(ctx, "ahrefs/site-explorer-organic-competitors", sandbase.Params{
		"country": "us",
		"date": "2026-11-01",
		"target": "ahrefs.com",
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

Same call via the path form: `POST /v1/api/ahrefs/site-explorer-organic-competitors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Report date in YYYY-MM-DD format. Use today's date for current values.  |
| `limit` | integer |  | Maximum number of rows to return (1-50, default 10). Each returned row is charged, so this caps the cost of one call. default `10`; range 1–50 |
| `scope` | string |  | Scope of the target: exact (this URL only), prefix (URLs starting with the target), domain (the domain without subdomains), or subdomains (default — the domain and all its subdomains). one of: `exact`, `prefix`, `domain`, `subdomains`; default `"subdomains"` |
| `where` | string |  | JSON filter expression (see the Ahrefs filter syntax docs). Filterable fields: competitor_domain, domain_rating, keywords_common, share, traffic.  |
| `target` | string | yes | The target of the report: a domain ('example.com') or a URL ('https://example.com/page').  |
| `country` | string | yes | Two-letter country code (ISO 3166-1 alpha-2), e.g. 'us'.  |
| `order_by` | string |  | Sort order: 'field' or 'field:desc', comma-separated. Sortable fields: competitor_domain, domain_rating, keywords_common, share, traffic.  |
| `protocol` | string |  | Protocol of the target: both (default), http, or https. one of: `both`, `http`, `https`; default `"both"` |

## Details

Find domains competing with a target in organic search, with keyword overlap.

### Pricing

- Inspect reference unit price: $0.00903 USD per result.
- Final settlement uses the provider-reported actual cost after strict validation; the reference price is not used to infer the final charge.

---
Machine-readable: [`catalog/models/ahrefs/site-explorer-organic-competitors.json`](../../../catalog/models/ahrefs/site-explorer-organic-competitors.json) · Store page: https://www.sandbase.ai/model/ahrefs/site-explorer-organic-competitors
