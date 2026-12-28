# Baidu Board By Tab API: pricing, parameters and code examples

`baidu/board-by-tab` · data API · Baidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=baidu%2Fboard-by-tab#inspect)

**Price:** $0.03 per call · **Modes:** sync

General-purpose endpoint to retrieve any board tab (realtime, novel, movie, teleplay) with optional tag filtering. Returns ranked items and available filter tags.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=baidu%2Fboard-by-tab#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=baidu%2Fboard-by-tab#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu/board-by-tab", "tab": "realtime"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('baidu/board-by-tab', {'tab': 'realtime'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("baidu/board-by-tab", {
  "tab": "realtime"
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
	result, err := c.Run(ctx, "baidu/board-by-tab", sandbase.Params{
		"tab": "realtime",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/baidu/board-by-tab` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tab` | string | yes | Board tab name: realtime, novel, movie, teleplay. one of: `realtime`, `novel`, `movie`, `teleplay` |
| `tag` | string |  | Optional category/genre filter tag. Available tags are returned in the tags_available field of any board response.  |

## Details

General-purpose endpoint to retrieve any board tab (realtime, novel, movie, teleplay) with optional tag filtering. Returns ranked items and available filter tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "baidu/board-by-tab", "tab": "realtime", "tag": "xuanhuan"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tab` | string | Yes | Board tab name: realtime, novel, movie, teleplay. One of: `realtime`, `novel`, `movie`, `teleplay`. |
| `tag` | string | No | Optional category/genre filter tag. Available tags are returned in the tags_available field of any board response. |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/baidu/board-by-tab.json`](../../../catalog/models/baidu/board-by-tab.json) · Store page: https://www.sandbase.ai/model/baidu/board-by-tab
