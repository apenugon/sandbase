# Influencers.club Dictionary Niche API: pricing, parameters and code examples

`influencers-club/dictionary-niche` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-niche#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Niche.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-niche#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-niche#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-niche"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-niche', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-niche", {});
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
	result, err := c.Run(ctx, "influencers-club/dictionary-niche", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-niche` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |
| `platform` | string |  | Platform.  |

## Details

The Influencers.club Dictionary Niche API returns a list of standardized niche and category names used to classify content creators. It accepts optional request parameters including a text search query, an offset integer for pagination, and a platform identifier. When called with an empty request body, it returns an array of all available top-level niche labels.

### Use cases

- Populate category dropdown menus and filter controls in creator discovery dashboards.
- Validate niche filter values before submitting discovery and search API requests.
- Provide typeahead search suggestions for industry verticals using the search query parameter.
- Map internal product categories to standardized influencer niche classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-niche" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `search` | string | No | Search. |
| `offset` | number | No | Offset. |
| `platform` | string | No | Platform. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  "Adult Content"
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Standardized niche vertical name representing a broad creator domain. |
| `[]` | Plain-text category label, such as Arts & Design or Automotive & Transportation. |
| `[]` | Top-level classifier string used as an input filter for creator discovery endpoints. |
| `[]` | Dictionary taxonomy term identifying an industry vertical. |
| `[]` | Valid classifier value applicable to specific platforms via the platform query parameter. |

### Notes

- Pagination is controlled manually using the numeric offset parameter.
- Results can be filtered by keyword using the search parameter, or restricted to a specific network using the platform parameter.
- An empty request payload returns the full list of top-level niche categories.
- To access more granular categories under each vertical, query [influencers-club/dictionary-sub-niche](/apis/influencers-club/dictionary-sub-niche).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-niche.json`](../../../catalog/models/influencers-club/dictionary-niche.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-niche
