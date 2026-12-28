# BOSS Zhipin Recommend Jobs API: pricing, parameters and code examples

`boss-zhipin/recommend-jobs` · data API · BOSS Zhipin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/boss-zhipin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=boss-zhipin%2Frecommend-jobs#inspect)

**Price:** $0.03 per call · **Modes:** sync

Retrieve recommended and trending job listings from the BOSS直聘 homepage.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=boss-zhipin%2Frecommend-jobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=boss-zhipin%2Frecommend-jobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "boss-zhipin/recommend-jobs", "city": "100010000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('boss-zhipin/recommend-jobs', {'city': '100010000'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("boss-zhipin/recommend-jobs", {
  "city": "100010000"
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
	result, err := c.Run(ctx, "boss-zhipin/recommend-jobs", sandbase.Params{
		"city": "100010000",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/boss-zhipin/recommend-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | City code for filtering jobs. Supported values: 100010000 (all cities), 101010100 (Beijing), 101020100 (Shanghai), 101280100 (Guangzhou), 101280600 (Shenzhen), 101210100 (Hangzhou), 101270100 (Chengdu), 101190100…  |

## Details

Retrieve recommended and trending job listings from the BOSS直聘 homepage.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "boss-zhipin/recommend-jobs", "city": "100010000"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | No | City code for filtering jobs. Supported values: 100010000 (all cities), 101010100 (Beijing), 101020100 (Shanghai), 101280100 (Guangzhou), 101280600 (Shenzhen), 101210100 (Hangzhou), 101270100 (Chengdu), 101190100 (Nanjin |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/boss-zhipin/recommend-jobs.json`](../../../catalog/models/boss-zhipin/recommend-jobs.json) · Store page: https://www.sandbase.ai/model/boss-zhipin/recommend-jobs
