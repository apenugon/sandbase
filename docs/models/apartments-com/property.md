# Apartments.com Property API: pricing, parameters and code examples

`apartments-com/property` · data API · Apartments.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/apartments-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=apartments-com%2Fproperty#inspect)

**Price:** $0.00015 per call · **Modes:** async

Get an Apartments.com rental property by URL with floor plans, rent, availability, amenities, fees, pet policy and contact info.

## Pricing

- **$0.00015 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=apartments-com%2Fproperty#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=apartments-com%2Fproperty#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "apartments-com/property", "url": "https://www.apartments.com/edison-austin-austin-tx/40n18nj/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('apartments-com/property', {'url': 'https://www.apartments.com/edison-austin-austin-tx/40n18nj/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("apartments-com/property", {
  "url": "https://www.apartments.com/edison-austin-austin-tx/40n18nj/"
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
	result, err := c.Run(ctx, "apartments-com/property", sandbase.Params{
		"url": "https://www.apartments.com/edison-austin-austin-tx/40n18nj/",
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

Same call via the path form: `POST /v1/api/apartments-com/property` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Apartments.com property URL ending in its seven-character listing ID, without query parameters. Alpha: availability may vary by location or property. Returns available fields for the requested property. Prices may…  |
| `timeout` | number |  | Seconds the data source may spend before giving up (max 50, default 50). A timed-out call is not billed. default `50`; range –50 |

## Details

Get an Apartments.com rental property by URL with floor plans, rent, availability, amenities, fees, pet policy and contact info.

---
Machine-readable: [`catalog/models/apartments-com/property.json`](../../../catalog/models/apartments-com/property.json) · Store page: https://www.sandbase.ai/model/apartments-com/property
