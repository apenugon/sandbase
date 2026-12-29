# GitHub Trending Developers API: pricing, parameters and code examples

`github/trending-developers` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Ftrending-developers#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

List trending GitHub developers (rank, username, name, avatar, and their most popular repository), optionally filtered by programming language and time range.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Ftrending-developers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Ftrending-developers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/trending-developers", "since": "weekly", "language": "go"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/trending-developers', {'since': 'weekly', 'language': 'go'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/trending-developers", {
  "since": "weekly",
  "language": "go"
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
	result, err := c.Run(ctx, "github/trending-developers", sandbase.Params{
		"since": "weekly",
		"language": "go",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/trending-developers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `since` | string |  | Trending range: daily, weekly, or monthly (defaults to daily). one of: `daily`, `weekly`, `monthly` |
| `language` | string |  | Programming language to filter trending developers (e.g. javascript, python, go).  |

## Details

List trending GitHub developers (rank, username, name, avatar, and their most popular repository), optionally filtered by programming language and time range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "github/trending-developers", "since": "weekly", "language": "go"}'
```

The result is returned in `outputs[0].data`. Lookups that find nothing fail with a not-found error.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Programming language to filter trending developers (e.g. javascript, python, go). |
| `since` | string | No | Trending range: daily, weekly, or monthly (defaults to daily). One of: `daily`, `weekly`, `monthly`. |

### Pricing

Billed at the actual cost of each call, about $0.0012 per request. A call can cost more when the first data source fails and another one answers. Failed calls and lookups that find nothing are not charged.

---
Machine-readable: [`catalog/models/github/trending-developers.json`](../../../catalog/models/github/trending-developers.json) · Store page: https://www.sandbase.ai/model/github/trending-developers
