# Google Maps Contributor Reviews API: pricing, parameters and code examples

`google-maps/contributor-reviews` · data API · Google Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-maps%2Fcontributor-reviews#inspect)

**Price:** $0.00015 per call · **Modes:** async

Get up to 200 reviews written by one Google Maps contributor.

## Pricing

- **$0.00015 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Fcontributor-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Fcontributor-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<contributor_id>` with the 10–32 digits from the Google Maps contributor URL. Keep the quotes and omit the rest of the URL.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/contributor-reviews", "contributor_id": "<contributor_id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-maps/contributor-reviews', {'contributor_id': '<contributor_id>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-maps/contributor-reviews", {
  "contributor_id": "<contributor_id>"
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
	result, err := c.Run(ctx, "google-maps/contributor-reviews", sandbase.Params{
		"contributor_id": "<contributor_id>",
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

Same call via the path form: `POST /v1/api/google-maps/contributor-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Two-letter country code. Default 'us'.  |
| `hl` | string |  | Review and interface language, such as 'en', 'en-US', or 'fr'. Default 'en'.  |
| `limit` | integer |  | Number of reviews to return, 1-200. Default 200. range 1–200 |
| `contributor_id` | string | yes | 10 to 32 digit ID from a Google Maps contributor URL.  |

## Details

Get up to 200 reviews written by one Google Maps contributor.

---
Machine-readable: [`catalog/models/google-maps/contributor-reviews.json`](../../../catalog/models/google-maps/contributor-reviews.json) · Store page: https://www.sandbase.ai/model/google-maps/contributor-reviews
