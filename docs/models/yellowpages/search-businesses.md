# Yellow Pages Search Businesses API: pricing, parameters and code examples

`yellowpages/search-businesses` · data API · Yellow Pages · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yellow-pages.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yellowpages%2Fsearch-businesses#inspect)

**Price:** $0.03 per call · **Modes:** sync

Full-text search for businesses by keyword and location on YellowPages.com.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yellowpages%2Fsearch-businesses#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yellowpages%2Fsearch-businesses#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yellowpages/search-businesses", "query": "plumber", "location": "new york ny"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yellowpages/search-businesses', {'query': 'plumber', 'location': 'new york ny'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yellowpages/search-businesses", {
  "query": "plumber",
  "location": "new york ny"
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
	result, err := c.Run(ctx, "yellowpages/search-businesses", sandbase.Params{
		"query": "plumber",
		"location": "new york ny",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yellowpages/search-businesses` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Starting page number for pagination default `1` |
| `limit` | integer |  | Maximum number of results to return across all pages default `500` |
| `query` | string | yes | Search keyword (e.g., 'plumber', 'restaurant', 'dentist')  |
| `location` | string | yes | Location to search in (e.g., 'new york ny', 'los angeles ca')  |

## Details

Full-text search for businesses by keyword and location on YellowPages.com.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "yellowpages/search-businesses", "page": 1, "limit": 5, "query": "plumber", "location": "new york ny"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | Yes | Location to search in (e.g., 'new york ny', 'los angeles ca') |
| `query` | string | Yes | Search keyword (e.g., 'plumber', 'restaurant', 'dentist') |
| `limit` | integer | No | Maximum number of results to return across all pages |
| `page` | integer | No | Starting page number for pagination |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yellowpages/search-businesses.json`](../../../catalog/models/yellowpages/search-businesses.json) · Store page: https://www.sandbase.ai/model/yellowpages/search-businesses
