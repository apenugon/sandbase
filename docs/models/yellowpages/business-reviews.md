# Yellow Pages Business Reviews API: pricing, parameters and code examples

`yellowpages/business-reviews` · data API · Yellow Pages · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yellow-pages.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yellowpages%2Fbusiness-reviews#inspect)

**Price:** $0.03 per call · **Modes:** sync

Retrieve customer reviews for a business from its YellowPages detail page. Returns review author, date, star rating, optional title, and review text. Returns an empty array if the business has no reviews.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yellowpages%2Fbusiness-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yellowpages%2Fbusiness-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yellowpages/business-reviews", "url": "https://www.yellowpages.com/new-york-ny/mip/punch-28771538"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yellowpages/business-reviews', {'url': 'https://www.yellowpages.com/new-york-ny/mip/punch-28771538'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yellowpages/business-reviews", {
  "url": "https://www.yellowpages.com/new-york-ny/mip/punch-28771538"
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
	result, err := c.Run(ctx, "yellowpages/business-reviews", sandbase.Params{
		"url": "https://www.yellowpages.com/new-york-ny/mip/punch-28771538",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yellowpages/business-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Full YellowPages business URL or path (e.g., 'https://www.yellowpages.com/new-york-ny/mip/punch-28771538')  |

## Details

Retrieve customer reviews for a business from its YellowPages detail page. Returns review author, date, star rating, optional title, and review text. Returns an empty array if the business has no reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "yellowpages/business-reviews", "url": "https://www.yellowpages.com/new-york-ny/mip/punch-28771538"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Full YellowPages business URL or path (e.g., 'https://www.yellowpages.com/new-york-ny/mip/punch-28771538') |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yellowpages/business-reviews.json`](../../../catalog/models/yellowpages/business-reviews.json) · Store page: https://www.sandbase.ai/model/yellowpages/business-reviews
