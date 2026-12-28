# npm Suggest Packages API: pricing, parameters and code examples

`npm/suggest-packages` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/npm.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=npm%2Fsuggest-packages#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=npm%2Fsuggest-packages#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=npm%2Fsuggest-packages#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/suggest-packages", "query": "react-rout"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/suggest-packages', {'query': 'react-rout'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("npm/suggest-packages", {
  "query": "react-rout"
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
	result, err := c.Run(ctx, "npm/suggest-packages", sandbase.Params{
		"query": "react-rout",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/npm/suggest-packages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Prefix or words typed so far, e.g. `react-rout`.  |

## Details

The npm Suggest Packages API returns typeahead package suggestions for a given search query or prefix. It accepts a partial package name and returns matching packages alongside their latest version, publisher, download counts, and dependent metrics. For paginated full-text catalog search instead of autocomplete, use [npm/search-packages](/apis/npm/search-packages).

### Use cases

- Powering real-time package autocomplete dropdowns in developer tools and web search bars.
- Resolving partial or misspelled package names to valid npm package names before running installations.
- Quickly checking weekly download volume and dependent counts for candidate packages.
- Looking up the latest published version and release date for a package prefix.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/suggest-packages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "react-rout"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Prefix or words typed so far, e.g. `react-rout`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797196967399,
  "query": "react-rout",
  "source_url": "https://www.npmjs.com/search/suggestions?q=react-rout",
  "suggestions": [
    {
      "dependents": 0,
      "description": "Ouroboros, the agent harness: agents with durable memory that live where you talk (terminal, Teams, iMessage, mail, voice) and use real tools. Start with npx...",
      "downloads": {
        "monthly": 183346,
        "weekly": 23260
      },
      "name": "@ouro.bot/cli",
      "package_url": "https://www.npmjs.com/package/@ouro.bot/cli",
      "published_at": "2026-12-09T11:08:13.252Z",
      "publisher": "GitHub Actions",
      "version": "0.1.0-alpha.1836"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds when the suggestions were fetched. |
| `query` | The query prefix submitted in the request. |
| `suggestions[]` | List of recommended package matches for the query prefix. |
| `suggestions[].name` | Full npm package name, including the scope prefix if applicable. |
| `suggestions[].version` | Latest version string published for the suggested package. |
| `suggestions[].description` | Package description text taken from its manifest. |
| `suggestions[].downloads.weekly` | Number of times the package was downloaded over the past seven days. |
| `suggestions[].downloads.monthly` | Number of times the package was downloaded over the past thirty days. |
| `suggestions[].dependents` | Count of other public npm packages that declare this package as a dependency. |
| `suggestions[].published_at` | Publication date and time of the latest release in ISO 8601 format. |

### Notes

- Pass partial names, scopes, or full package names in the `query` parameter (e.g., `react-rout`).
- Returns a fixed, limited set of top-ranked matches intended for typeahead displays; pagination is not supported.
- For complete, paginated search results with custom filters and sorting, use [npm/search-packages](/apis/npm/search-packages).
- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/suggest-packages.json`](../../../catalog/models/npm/suggest-packages.json) · Store page: https://www.sandbase.ai/model/npm/suggest-packages
