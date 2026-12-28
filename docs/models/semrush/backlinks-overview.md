# Semrush Backlinks Overview API: pricing, parameters and code examples

`semrush/backlinks-overview` · data API · Semrush · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/semrush.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=semrush%2Fbacklinks-overview#inspect)

**Price:** $0.004 per call · **Modes:** sync

Backlink summary for a domain or URL: Authority Score, total backlinks, referring domains, URLs and IPs.

## Pricing

- **$0.004 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=semrush%2Fbacklinks-overview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=semrush%2Fbacklinks-overview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "semrush/backlinks-overview", "target": "nike.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('semrush/backlinks-overview', {'target': 'nike.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("semrush/backlinks-overview", {
  "target": "nike.com"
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
	result, err := c.Run(ctx, "semrush/backlinks-overview", sandbase.Params{
		"target": "nike.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/semrush/backlinks-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `target` | string | yes | Domain, subdomain or URL to analyze, e.g. "nike.com".  |

## Details

Backlink summary for a domain or URL: Authority Score, total backlinks, referring domains, URLs and IPs.

The result is returned in `outputs[0].data` as the official Semrush API response, unchanged.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/semrush/backlinks-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "nike.com"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Domain, subdomain or URL to analyze, e.g. "nike.com". |

### Pricing

Flat price per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/semrush/backlinks-overview.json`](../../../catalog/models/semrush/backlinks-overview.json) · Store page: https://www.sandbase.ai/model/semrush/backlinks-overview
