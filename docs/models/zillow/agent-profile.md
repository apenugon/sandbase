# Zillow Agent Profile API: pricing, parameters and code examples

`zillow/agent-profile` · data API · Zillow · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zillow.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zillow%2Fagent-profile#inspect)

**Price:** $0.0008 per call (free daily quota) · **Modes:** sync

Fetch one Zillow real estate agent's profile by URL: name, phone, email, brokerage, rating, review count, sales, and service areas.

## Pricing

- **$0.0008 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=zillow%2Fagent-profile) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=zillow%2Fagent-profile)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zillow%2Fagent-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zillow%2Fagent-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zillow/agent-profile", "url": "https://www.zillow.com/profile/gregorycarlsonATX/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zillow/agent-profile', {'url': 'https://www.zillow.com/profile/gregorycarlsonATX/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zillow/agent-profile", {
  "url": "https://www.zillow.com/profile/gregorycarlsonATX/"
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
	result, err := c.Run(ctx, "zillow/agent-profile", sandbase.Params{
		"url": "https://www.zillow.com/profile/gregorycarlsonATX/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zillow/agent-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Zillow agent profile URL (e.g. https://www.zillow.com/profile/gregorycarlsonATX/).  |

## Details

Fetch one Zillow real estate agent's profile by URL: name, phone, email, brokerage, rating, review count, sales, and service areas.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "zillow/agent-profile", "url": "https://www.zillow.com/profile/gregorycarlsonATX/"}'
```

The result is returned in `outputs[0].data`. Lookups that find nothing fail with a not-found error.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Zillow agent profile URL (e.g. https://www.zillow.com/profile/gregorycarlsonATX/). |

### Pricing

Flat $0.0008 per call. Failed calls and lookups that find nothing are not charged.

---
Machine-readable: [`catalog/models/zillow/agent-profile.json`](../../../catalog/models/zillow/agent-profile.json) · Store page: https://www.sandbase.ai/model/zillow/agent-profile
