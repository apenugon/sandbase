# Amazon France Suggestions API: pricing, parameters and code examples

`amazon-fr/suggestions` · data API · Amazon France · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon-france.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon-fr%2Fsuggestions#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Expand or correct a shopper's partial query before calling `search`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon-fr%2Fsuggestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon-fr%2Fsuggestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-fr/suggestions", "prefix": "clavier"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-fr/suggestions', {'prefix': 'clavier'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon-fr/suggestions", {
  "prefix": "clavier"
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
	result, err := c.Run(ctx, "amazon-fr/suggestions", sandbase.Params{
		"prefix": "clavier",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon-fr/suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `alias` | string |  | Department alias as used in amazon.fr's search box (aps, computers, electronics, books...). Default aps. Pattern: ^[a-z0-9-]{1,40}$.  |
| `limit` | number |  | Maximum suggestions, 1 to 11. Default 10.  |
| `prefix` | string | yes | Typed prefix, e.g. `clavier`.  |

## Details

This API returns search autocomplete suggestions from Amazon France (amazon.fr) based on a typed keyword prefix. It accepts a search prefix, an optional department alias, and an optional suggestion count limit. It is typically used to complete or expand partial queries before calling search endpoints.

### Use cases

- Populate real-time autocomplete dropdowns in search bars targeting French shoppers.
- Scope query recommendations to specific departments such as electronics or books.
- Discover trending and common search phrases related to a base product keyword.
- Normalize and expand partial queries before querying the [amazon-fr/search](/apis/amazon-fr/search) API.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-fr/suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prefix": "clavier"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `alias` | string | No | Department alias as used in amazon.fr's search box (aps, computers, electronics, books...). Default aps. Pattern: ^[a-z0-9-]{1,40}$. |
| `limit` | number | No | Maximum suggestions, 1 to 11. Default 10. |
| `prefix` | string | Yes | Typed prefix, e.g. `clavier`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alias": "aps",
  "count": 10,
  "country": "FR",
  "marketplace_id": "A13V1IB3VIYZZH",
  "observed_at_ms": 1798333115585,
  "predictive_text": "clavier",
  "prefix": "clavier",
  "suggestions": [
    {
      "ref_tag": "nb_sb_ss_mvt-t11-ranker_1_7",
      "type": "KEYWORD",
      "value": "clavier gaming"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alias` | Amazon department alias used to filter the suggestions, such as aps for all departments. |
| `count` | Total number of suggestion objects returned in the response. |
| `marketplace_id` | Amazon marketplace identifier string for Amazon France (A13V1IB3VIYZZH). |
| `observed_at_ms` | Unix timestamp in milliseconds when the completion data was retrieved. |
| `prefix` | The input text prefix that was used to generate suggestions. |
| `suggestions[]` | List of keyword suggestion objects matching the requested prefix. |
| `suggestions[].type` | Suggestion type category, such as KEYWORD. |
| `suggestions[].value` | The suggested search query string. |
| `suggestions[].ref_tag` | Amazon referral tracking tag string associated with the specific suggestion. |

### Notes

- The `limit` parameter must be an integer between 1 and 11, with a default value of 10.
- The `alias` parameter accepts alphanumeric strings and hyphens (up to 40 characters), defaulting to `aps` for all departments.
- Suggested keyword values can be passed directly to [amazon-fr/search](/apis/amazon-fr/search) to fetch product listings.
- Data comes from Amazon France and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-fr/suggestions.json`](../../../catalog/models/amazon-fr/suggestions.json) · Store page: https://www.sandbase.ai/model/amazon-fr/suggestions
