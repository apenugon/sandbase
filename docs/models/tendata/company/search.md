# Trade Company Search API: pricing, parameters and code examples

`tendata/company/search` · data API · Tendata · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tendata.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tendata%2Fcompany%2Fsearch#inspect)

**Price:** $0 per run · **Modes:** async

Fuzzy-match a company name to trade company IDs, optionally filtered by ISO3 country code, for use in other customs trade queries.

## Pricing

- **$0 per run** (USD)
- Formula: `0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tendata%2Fcompany%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tendata%2Fcompany%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tendata/company/search", "name": "apple", "pageNo": 1, "pageSize": 3}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tendata/company/search', {'name': 'apple', 'pageNo': 1, 'pageSize': 3})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tendata/company/search", {
  "name": "apple",
  "pageNo": 1,
  "pageSize": 3
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "tendata/company/search", sandbase.Params{
		"name": "apple",
		"pageNo": 1,
		"pageSize": 3,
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

Same call via the path form: `POST /v1/api/tendata/company/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Company name keyword to match.  |
| `pageNo` | integer | yes | Page number, starting at 1. range 1–9007199254740991 |
| `pageSize` | integer | yes | Rows per page (1-20). Each returned row is billed, so this caps the cost of one call. range 1–20 |
| `countryCodes` | string |  | ISO3 country code(s), comma-separated (e.g. 'USA,TUR,ECU').  |

## Details

Fuzzy-match a company name to trade company IDs, optionally filtered by ISO3 country code, for use in other customs trade queries.

---
Machine-readable: [`catalog/models/tendata/company/search.json`](../../../../catalog/models/tendata/company/search.json) · Store page: https://www.sandbase.ai/model/tendata/company/search
