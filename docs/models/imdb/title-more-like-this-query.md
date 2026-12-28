# IMDb Recommendations API: pricing, parameters and code examples

`imdb/title-more-like-this-query` · data API · IMDb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/imdb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=imdb%2Ftitle-more-like-this-query#inspect)

**Price:** $0.007143 per call · **Modes:** sync

Get IMDb titles similar to a specified title ID using selected language and country preferences. Use it to support related-title discovery, recommendations, or catalog curation.

## Pricing

- **$0.007143 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=imdb%2Ftitle-more-like-this-query#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=imdb%2Ftitle-more-like-this-query#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "imdb/title-more-like-this-query", "id": "tt0111161"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('imdb/title-more-like-this-query', {'id': 'tt0111161'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("imdb/title-more-like-this-query", {
  "id": "tt0111161"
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
	result, err := c.Run(ctx, "imdb/title-more-like-this-query", sandbase.Params{
		"id": "tt0111161",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/imdb/title-more-like-this-query` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | The IMDb title identifier in tt<digits> format.  |
| `languageCountry` | string |  | Language and country preferences. one of: `en_US`, `fr_CA`, `fr_FR`, `de_DE`, `hi_IN`, `it_IT`, `pt_BR`, `es_ES`, `es_US`, `es_MX`; default `"en_US"` |

## Details

Returns a list of IMDb title IDs that IMDb considers similar to a given title. It needs one IMDb title ID in `tt<digits>` format, and it accepts an optional `languageCountry` value.

### Use cases

- Build a "more like this" row on a movie page from the returned title IDs.
- Seed a recommendation list for a film you already know, such as `tt0111161`.
- Expand a catalog by collecting titles related to your existing entries.
- Chain the returned IDs into other IMDb calls to fill in names, plots, and ratings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/imdb/title-more-like-this-query" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "tt0111161"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | The IMDb title identifier in tt<digits> format. |
| `languageCountry` | string | No | Language and country preferences. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "title": {
    "connections": {
      "edges": []
    },
    "moreLikeThisTitles": {
      "edges": [
        {
          "node": {
            "id": "tt0114369"
          }
        }
      ]
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title.moreLikeThisTitles.edges[]` | One similar title per list item. |
| `title.moreLikeThisTitles.edges[].node.id` | IMDb ID of a similar title, in `tt<digits>` format. For `tt0111161` the response includes `tt0114369`, `tt0120689`, and `tt0108052`. |
| `title.connections.edges[]` | List of connected titles. It was empty in this response, so some titles may return no connections. |

### Notes

- The response holds IDs only. Pass each `node.id` to [IMDb Base Info](/apis/imdb/title-base-query) to get the title name and basic details.
- For story text on a returned title, call [IMDb Plot Summary](/apis/imdb/title-plot-query) with its ID.
- Get the `id` input from the IMDb title page URL. It starts with `tt` followed by digits.
- `languageCountry` accepts `en_US`, `fr_CA`, `fr_FR`, `de_DE`, `hi_IN`, `it_IT`, `pt_BR`, `es_ES`, `es_US`, or `es_MX`. The default is `en_US`.

### Pricing

$0.007143 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/imdb/title-more-like-this-query.json`](../../../catalog/models/imdb/title-more-like-this-query.json) · Store page: https://www.sandbase.ai/model/imdb/title-more-like-this-query
