# Crossref Funders Search API: pricing, parameters and code examples

`crossref/funders-search` · data API · Crossref · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crossref.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crossref%2Ffunders-search#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Search the Crossref Funder Registry by organization name or acronym (for example National Institutes of Health or Wellcome Trust) to discover funder IDs for filtering works/search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Ffunders-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Ffunders-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crossref/funders-search", "query": "Wellcome Trust"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crossref/funders-search', {'query': 'Wellcome Trust'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crossref/funders-search", {
  "query": "Wellcome Trust"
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
	result, err := c.Run(ctx, "crossref/funders-search", sandbase.Params{
		"query": "Wellcome Trust",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crossref/funders-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rows` | number |  | Results per page, 1 to 50 (default 10).  |
| `query` | string | yes | Funding organization name or acronym to search (for example Wellcome Trust or NSF).  |
| `offset` | number |  | Zero-based result offset (0 to 10,000).  |

## Details

This API searches the Crossref Funder Registry and returns matching funding organizations with their canonical names, aliases, numeric IDs, DOIs, and geographic locations. It accepts a search query string containing an organization name or acronym, along with optional pagination parameters.

### Use cases

- Look up Crossref funder IDs to filter publications in the works search endpoint.
- Resolve organization acronyms and abbreviations to canonical funder names and DOIs.
- Retrieve the country of origin for specific scientific grantmakers and funding agencies.
- Trace organizational changes and mergers using identifier succession fields.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crossref/funders-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Wellcome Trust", "rows": 5}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Funding organization name or acronym to search (for example Wellcome Trust or NSF). |
| `rows` | number | No | Results per page, 1 to 50 (default 10). |
| `offset` | number | No | Zero-based result offset (0 to 10,000). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Bibliographic metadata from Crossref (https://api.crossref.org; factual bibliographic metadata is copyright-free / CC0). Abstracts are included only when the...",
  "items": [
    {
      "alt_names": [
        "WT"
      ],
      "doi": "10.13039/100010269",
      "id": "100010269",
      "location": "United Kingdom",
      "name": "Wellcome Trust",
      "replaced_by": [],
      "replaces": [
        "100004440"
      ],
      "uri": "https://doi.org/10.13039/100010269"
    }
  ],
  "items_per_page": 5,
  "total_results": 4
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_results` | Total number of funding organizations matching the query across all pages. |
| `items_per_page` | Number of funder records returned in the current response page. |
| `items[].id` | Unique Crossref Funder Registry numeric identifier as a string. |
| `items[].name` | Canonical primary name of the funding organization. |
| `items[].alt_names[]` | Alternative names, historical titles, and acronyms associated with the funder. |
| `items[].doi` | Digital Object Identifier assigned to the funder, using the 10.13039 registry prefix. |
| `items[].uri` | Resolvable HTTPS URI linking to the funder's official DOI. |
| `items[].location` | Country where the funding organization is located. |
| `items[].replaces[]` | List of numeric funder IDs that this organization has officially replaced or absorbed. |

### Notes

- Pagination is configured with `rows` (1 to 50, defaults to 10) and a zero-based `offset` (0 to 10,000).
- Searches support full organization names as well as acronyms like 'NIH' or 'WT'.
- Funder IDs discovered here can be queried directly in [crossref/funders-get](/apis/crossref/funders-get) or used as filters in [crossref/works-search](/apis/crossref/works-search).
- Data comes from Crossref and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crossref/funders-search.json`](../../../catalog/models/crossref/funders-search.json) · Store page: https://www.sandbase.ai/model/crossref/funders-search
