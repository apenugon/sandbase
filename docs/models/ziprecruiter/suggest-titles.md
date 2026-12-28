# ZipRecruiter Suggest Titles API: pricing, parameters and code examples

`ziprecruiter/suggest-titles` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ziprecruiter.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fsuggest-titles#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Normalize free text into a title ZipRecruiter knows before search_jobs or salary.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ziprecruiter%2Fsuggest-titles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ziprecruiter%2Fsuggest-titles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/suggest-titles", "prefix": "Austin, T"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/suggest-titles', {'prefix': 'Austin, T'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ziprecruiter/suggest-titles", {
  "prefix": "Austin, T"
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
	result, err := c.Run(ctx, "ziprecruiter/suggest-titles", sandbase.Params{
		"prefix": "Austin, T",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ziprecruiter/suggest-titles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prefix` | string | yes | Prefix.  |

## Details

The ZipRecruiter Suggest Titles API returns up to 10 standardized job title recommendations matching a search prefix. It requires a single input parameter, prefix, representing the partial query string. The output helps standardize user input prior to downstream search or compensation lookups.

### Use cases

- Providing interactive autocomplete recommendations in job search input fields.
- Normalizing raw user-entered titles before running queries against the job search endpoint.
- Standardizing job titles prior to fetching market compensation benchmarks.
- Guiding candidate input during profile setup and resume creation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/suggest-titles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prefix": "Austin, T"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `prefix` | string | Yes | Prefix. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797168238269,
  "prefix": "Austin, T",
  "suggestions": [
    {
      "label": "austin texas",
      "value": "austin texas"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the suggestion response was generated. |
| `prefix` | The search prefix string submitted in the request. |
| `suggestions` | List of matching title suggestions, containing up to 10 items. |
| `suggestions[].label` | The formatted display label for the suggested job title. |
| `suggestions[].value` | The query value to use for standardized title lookups. |

### Notes

- Returns an empty suggestions array when no matching titles correspond to the submitted prefix.
- Results are capped at a maximum of 10 suggestions per request, with no pagination parameters.
- Normalized title values from this endpoint can be passed into [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs) or [ziprecruiter/salary](/apis/ziprecruiter/salary).
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/suggest-titles.json`](../../../catalog/models/ziprecruiter/suggest-titles.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/suggest-titles
