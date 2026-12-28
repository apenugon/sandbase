# Wikipedia Reference Languages API: pricing, parameters and code examples

`wikipedia/reference-languages` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Freference-languages#inspect)

**Price:** about $0.001 per call · **Modes:** sync

List the language codes Wikimedia projects use, with names and writing direction, to choose the language option or build a project identifier.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Freference-languages#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Freference-languages#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/reference-languages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/reference-languages', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/reference-languages", {});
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
	result, err := c.Run(ctx, "wikipedia/reference-languages", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/reference-languages` with the body above minus `model`.

## Details

This API returns the full list of languages associated with at least one Wikimedia project. It requires no path parameters, query parameters, or request body. The response provides language codes, English names, native autonyms, and text writing directions.

### Use cases

- Populate language selector menus in multi-language Wikipedia client applications.
- Apply correct text direction rules (left-to-right or right-to-left) to user interface containers based on selected language.
- Validate language code strings before dispatching queries to language-specific Wikipedia endpoints.
- Map Wikimedia language identifiers to project names alongside [wikipedia/reference-projects](/apis/wikipedia/reference-projects).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/reference-languages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "alternate_name": "Gagauz",
    "direction": "ltr",
    "identifier": "gag",
    "name": "Gagauz"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Top-level array containing language metadata objects. |
| `[].identifier` | The Wikimedia language code, consisting of two or three lowercase letters, occasionally with a hyphenated dialect suffix (e.g., 'gag', 'zh-yue'). |
| `[].name` | The standard English name of the language. |
| `[].alternate_name` | The autonym or native-script name of the language. |
| `[].direction` | The script reading direction, returning 'ltr' for left-to-right or 'rtl' for right-to-left. |

### Notes

- The endpoint accepts an empty request with no parameters or payload.
- Results are not paginated; all supported languages are returned in a single array.
- Language codes returned by this endpoint can be used with [wikipedia/reference-projects](/apis/wikipedia/reference-projects) to construct project domains and targets.
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/reference-languages.json`](../../../catalog/models/wikipedia/reference-languages.json) · Store page: https://www.sandbase.ai/model/wikipedia/reference-languages
