# EDINET Filing List API: pricing, parameters and code examples

`edinet/documents` · data API · EDINET · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/edinet.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=edinet%2Fdocuments#inspect)

**Price:** variable (reference: $1e-05) · **Modes:** sync

List the corporate disclosure documents filed with Japan's EDINET on a given date, with document ID, filer, document type, period and submission time.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$1e-05**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=edinet%2Fdocuments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=edinet%2Fdocuments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "edinet/documents", "date": "2026-11-10"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('edinet/documents', {'date': '2026-11-10'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("edinet/documents", {
  "date": "2026-11-10"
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
	result, err := c.Run(ctx, "edinet/documents", sandbase.Params{
		"date": "2026-11-10",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/edinet/documents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | File date in YYYY-MM-DD format.  |
| `type` | integer |  | Response mode: 1 for metadata only, 2 for metadata plus filing list. one of: `1`, `2`; default `1` |

## Details

List the corporate disclosure documents filed with Japan's EDINET on a given date, with document ID, filer, document type, period and submission time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/edinet/documents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-11-10", "type": 2}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | Yes | File date in YYYY-MM-DD format. |
| `type` | integer | No | Response mode: 1 for metadata only, 2 for metadata plus filing list. |

### Pricing

Billed at the actual upstream cost of each call (about $1e-05 for the request above). Failed calls are not charged.

---
Machine-readable: [`catalog/models/edinet/documents.json`](../../../catalog/models/edinet/documents.json) · Store page: https://www.sandbase.ai/model/edinet/documents
