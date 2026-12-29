# Firecrawl Trends Suggestions API: pricing, parameters and code examples

`firecrawl/trends-suggestions` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Ftrends-suggestions#inspect)

**Price:** variable (reference: $0.001) · **Modes:** sync

Disambiguate a term (Apple the company vs the fruit) before comparing interest.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Ftrends-suggestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Ftrends-suggestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-suggestions", "query": "pizz"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-suggestions', {'query': 'pizz'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/trends-suggestions", {
  "query": "pizz"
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
	result, err := c.Run(ctx, "firecrawl/trends-suggestions", sandbase.Params{
		"query": "pizz",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/trends-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Partial or full term to look up.  |

## Details

This API retrieves Knowledge Graph topic suggestions and identifiers for a partial or complete search query. It requires a single string parameter containing the term to look up. The resulting entity IDs can be used in downstream trends queries to track interest across topic variants and languages rather than literal search terms.

### Use cases

- Disambiguate terms with multiple meanings, such as separating a company name from a generic word, before comparing search metrics.
- Resolve entity identifiers to pass into trend tracking endpoints for aggregate topic analysis.
- Build search auto-suggest dropdowns that map partial user inputs to recognized Knowledge Graph topics.
- Check whether a specific brand, place, or concept has an established Knowledge Graph topic entry.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizz"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Partial or full term to look up. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797128261589,
  "query": "pizz",
  "suggestions": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the suggestion data was retrieved. |
| `query` | The search term or prefix that was submitted in the request. |
| `suggestions` | List of matching Knowledge Graph topics found for the query term. |

### Notes

- The `query` parameter accepts both full words and partial strings for autocompletion.
- The `suggestions` array returns empty if no recognized entities or topics match the submitted query string.
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-suggestions.json`](../../../catalog/models/firecrawl/trends-suggestions.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-suggestions
