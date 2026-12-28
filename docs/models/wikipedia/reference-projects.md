# Wikipedia Reference Projects API: pricing, parameters and code examples

`wikipedia/reference-projects` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Freference-projects#inspect)

**Price:** about $0.001 per call · **Modes:** sync

List the Wikimedia projects available for lookup, to find the project identifier for a language and project type, such as `ptwiki` for Portuguese Wikipedia or `frwiktionary`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Freference-projects#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Freference-projects#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/reference-projects"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/reference-projects', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/reference-projects", {});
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
	result, err := c.Run(ctx, "wikipedia/reference-projects", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/reference-projects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string |  | Only projects of this type, for example `wiki` for Wikipedia.  |
| `language` | string |  | Only projects in this language code, for example `de`.  |

## Details

The Wikipedia Reference Projects API returns a list of Wikimedia projects and their system identifiers, such as those for Wikipedia or Wiktionary editions. It accepts optional filter parameters for language code and project type, returning roughly 900 projects when queried without filters.

### Use cases

- Find the project identifier needed to query specific language editions of Wikimedia projects.
- List all available Wikipedia language editions by filtering on the project code.
- Retrieve base website URLs for Wikimedia projects matching a specific language code.
- Discover all Wikimedia project variants available for a less common or regional language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/reference-projects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Only projects in this language code, for example `de`. |
| `code` | string | No | Only projects of this type, for example `wiki` for Wikipedia. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "code": "wiki",
    "identifier": "gagwiki",
    "in_language": {
      "identifier": "gag"
    },
    "name": "Vikipediya",
    "url": "https://gag.wikipedia.org"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].code` | The project type classification, such as wiki for Wikipedia. |
| `[].identifier` | The unique internal identifier for the project, combining language code and project type (for example, gagwiki). |
| `[].in_language` | Object containing language metadata for the project. |
| `[].in_language.identifier` | The ISO language code associated with the project, such as gag or kbp. |
| `[].name` | The localized display name of the project in its target language. |
| `[].url` | The canonical HTTPS base URL of the project's website. |

### Notes

- Both language and code query parameters are optional; sending an empty object returns all projects.
- Use [wikipedia/reference-languages](/apis/wikipedia/reference-languages) to look up valid language codes to supply to the language parameter.
- The response returns an array directly at the root rather than nested inside an envelope object.
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/reference-projects.json`](../../../catalog/models/wikipedia/reference-projects.json) · Store page: https://www.sandbase.ai/model/wikipedia/reference-projects
