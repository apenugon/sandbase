# Amazon Germany Suggestions API: pricing, parameters and code examples

`amazon-de/suggestions` · data API · Amazon Germany · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon-germany.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon-de%2Fsuggestions#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You want the storefront's own query completions for a partial keyword before searching.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Fsuggestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Fsuggestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-de/suggestions", "query": "bosch akkuschrauber"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-de/suggestions', {'query': 'bosch akkuschrauber'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon-de/suggestions", {
  "query": "bosch akkuschrauber"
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
	result, err := c.Run(ctx, "amazon-de/suggestions", sandbase.Params{
		"query": "bosch akkuschrauber",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon-de/suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | number |  | Count.  |
| `query` | string | yes | Query.  |
| `language` | string |  | Storefront copy language (amazon.de `language` parameter). Default German.  |

## Details

This API returns search autocomplete suggestions from amazon.de based on a partial or full search term. It requires a query string, with optional parameters to set the maximum result count and the storefront language.

### Use cases

- Populating live search autocomplete dropdowns with suggestions identical to amazon.de.
- Identifying high-intent long-tail search phrases for the German e-commerce market.
- Researching consumer keyword trends to optimize product listing copy and tags.
- Generating candidate queries to run against [amazon-de/search](/apis/amazon-de/search).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-de/suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bosch akkuschrauber"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `language` | string | No | Storefront copy language (amazon.de `language` parameter). Default German. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "marketplace": "amazon.de",
  "observed_at_ms": 1798333103289,
  "query": "bosch akkuschrauber",
  "suggestions": [
    "bosch akkuschrauber"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The maximum number of autocomplete suggestions requested. |
| `marketplace` | The Amazon storefront domain used to fetch the suggestions. |
| `observed_at_ms` | The Unix timestamp in milliseconds recording when the suggestions were generated. |
| `query` | The prefix or search term submitted in the request. |
| `suggestions[]` | A list of completed search phrases suggested by the marketplace for the given query. |

### Notes

- The `language` parameter defaults to German (`de_DE`) if omitted.
- The `count` parameter defines the upper bound of returned suggestions in the `suggestions[]` list.
- Selected keyword suggestions can be passed directly to [amazon-de/search](/apis/amazon-de/search) to inspect product search results.
- Data comes from Amazon Germany and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-de/suggestions.json`](../../../catalog/models/amazon-de/suggestions.json) · Store page: https://www.sandbase.ai/model/amazon-de/suggestions
