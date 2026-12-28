# Reclame Aqui Segments API: pricing, parameters and code examples

`reclame-aqui/segments` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/reclame-aqui.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fsegments#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=reclame-aqui%2Fsegments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=reclame-aqui%2Fsegments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/segments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/segments', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("reclame-aqui/segments", {});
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
	result, err := c.Run(ctx, "reclame-aqui/segments", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/reclame-aqui/segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `main_segment` | string |  | Return only this main segment (shortname). Unknown shortnames are not_found. Pattern: ^[a-z0-9-]{1,120}$.  |

## Details

This API retrieves the complete category taxonomy tree used by Reclame Aqui, including main segments and their child sub-segments. It can return the entire hierarchy at once or filter by a specific main segment shortname.

### Use cases

- Look up valid main segment and sub-segment shortnames for querying segment rankings.
- Construct category-based navigation menus matching Reclame Aqui's industry structure.
- Map internal industry classifications to standard Reclame Aqui segment IDs and slugs.
- Extract public directory URLs for specific business categories on Reclame Aqui.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `main_segment` | string | No | Return only this main segment (shortname). Unknown shortnames are not_found. Pattern: ^[a-z0-9-]{1,120}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 33,
  "country": "BR",
  "language": "pt-BR",
  "observed_at_ms": 1797168194113,
  "segments": [
    {
      "children": [
        {
          "id": "mo5_N12cVs7TC11x",
          "shortname": "agencias-de-modelo",
          "title": "Agências de Modelo",
          "url": "https://www.reclameaqui.com.br/segmentos/agencias-de-atendimento-e-recrutamento/agencias-de-modelo/"
        }
      ],
      "id": "1",
      "shortname": "agencias-de-atendimento-e-recrutamento",
      "title": "Agências de Atendimento e Recrutamento"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of main segments returned in the response array. |
| `country` | Two-letter ISO country code associated with the taxonomy, such as BR. |
| `language` | Language and locale code for the returned titles, formatted as pt-BR. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the segment data was captured. |
| `segments[].id` | Unique numeric or alphanumeric identifier for the main segment. |
| `segments[].shortname` | URL-friendly slug for the main segment, used as a key in category filters. |
| `segments[].title` | Display title of the main segment in Portuguese. |
| `segments[].children[].id` | Unique identifier for the child sub-segment. |
| `segments[].children[].shortname` | URL-friendly slug for the sub-segment used to query specific segment rankings. |
| `segments[].children[].url` | Full Reclame Aqui directory URL for the sub-segment page. |

### Notes

- Use the optional `main_segment` parameter matching `^[a-z0-9-]{1,120}$` to filter the tree to a single top-level category.
- Passing an invalid or nonexistent `main_segment` shortname returns a not_found response.
- The returned shortname values serve as required category parameters for [reclame-aqui/segment-ranking](/apis/reclame-aqui/segment-ranking).
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/segments.json`](../../../catalog/models/reclame-aqui/segments.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/segments
