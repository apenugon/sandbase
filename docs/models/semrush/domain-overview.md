# Semrush Domain Overview API: pricing, parameters and code examples

`semrush/domain-overview` · data API · Semrush · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/semrush.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-overview#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Semrush rank, organic keywords, organic traffic, traffic cost and paid keywords for a domain.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=semrush%2Fdomain-overview) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=semrush%2Fdomain-overview)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=semrush%2Fdomain-overview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=semrush%2Fdomain-overview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "semrush/domain-overview", "domain": "nike.com", "database": "us"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('semrush/domain-overview', {'domain': 'nike.com', 'database': 'us'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("semrush/domain-overview", {
  "domain": "nike.com",
  "database": "us"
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
	result, err := c.Run(ctx, "semrush/domain-overview", sandbase.Params{
		"domain": "nike.com",
		"database": "us",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/semrush/domain-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domain` | string | yes | Domain to analyze, e.g. "nike.com".  |
| `database` | string | yes | Regional Semrush database, e.g. "us", "uk", "de". default `"us"` |

## Details

Semrush rank, organic keywords, organic traffic, traffic cost and paid keywords for a domain.

The result is returned in `outputs[0].data` as the official Semrush API response, unchanged.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/semrush/domain-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "nike.com", "database": "us"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `database` | string | No | Regional Semrush database, e.g. "us", "uk", "de". |
| `domain` | string | Yes | Domain to analyze, e.g. "nike.com". |

### Pricing

Flat price per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/semrush/domain-overview.json`](../../../catalog/models/semrush/domain-overview.json) · Store page: https://www.sandbase.ai/model/semrush/domain-overview
