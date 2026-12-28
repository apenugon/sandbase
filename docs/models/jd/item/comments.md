# JD.com Product Comments API: pricing, parameters and code examples

`jd/item/comments` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/jd-com.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fitem%2Fcomments#inspect)

**Price:** $0.028571 per call · **Modes:** sync

Get paginated customer comments for a JD.com product by item ID, for buyer feedback and product quality research.

## Pricing

- **$0.028571 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fitem%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fitem%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/item/comments", "itemId": "100207440191"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/item/comments', {'itemId': '100207440191'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/item/comments", {
  "itemId": "100207440191"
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
	result, err := c.Run(ctx, "jd/item/comments", sandbase.Params{
		"itemId": "100207440191",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/item/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | string |  | Page number for paginated comments.  |
| `itemId` | string | yes | A unique product identifier on JD.com (item ID).  |

## Details

Get paginated customer comments for a JD.com product by item ID, for buyer feedback and product quality research.

The response is the platform's original data structure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/item/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"itemId": "100207440191"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `itemId` | string | Yes | A unique product identifier on JD.com (item ID). |
| `page` | string | No | Page number for paginated comments. |

### Pricing

Flat price per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/item/comments.json`](../../../../catalog/models/jd/item/comments.json) · Store page: https://www.sandbase.ai/model/jd/item/comments
