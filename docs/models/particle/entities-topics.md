# Particle Entities Topics API: pricing, parameters and code examples

`particle/entities-topics` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fentities-topics#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to find the topic_id that podcasts/search, podcasts/list and the guest capabilities filter on.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fentities-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fentities-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-topics', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/entities-topics", {});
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
	result, err := c.Run(ctx, "particle/entities-topics", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/entities-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `parent_id` | string |  | Only children of this topic, by id, ancestry slug or path hash. Omit for the top-level roots.  |
| `ancestry_path` | string |  | Only the topic with exactly this path hash.  |
| `ancestry_path_prefix` | string |  | Only descendants under this path prefix.  |

## Details

This API navigates the podcast topic taxonomy tree one level at a time, returning topic identifiers, names, slugs, and ancestry hashes. It accepts optional hierarchy filters such as parent topic ID, ancestry path hash, or ancestry path prefix. Omitting the parent filter returns the top-level root topics.

### Use cases

- Retrieve top-level taxonomy roots to populate a primary category selection menu.
- Look up topic IDs required to filter show listings in [particle/podcasts-search](/apis/particle/podcasts-search) or [particle/podcasts-list](/apis/particle/podcasts-list).
- Traverse down into subcategories by querying child topics using a parent's topic ID.
- Obtain topic IDs to filter guest profiles and appearances in guest-related search endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `parent_id` | string | No | Only children of this topic, by id, ancestry slug or path hash. Omit for the top-level roots. |
| `ancestry_path` | string | No | Only the topic with exactly this path hash. |
| `ancestry_path_prefix` | string | No | Only descendants under this path prefix. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ancestry_path": "E-sJ7",
      "id": "FMABRApV",
      "name": "Society",
      "slug": "society"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | List of topic objects matching the requested hierarchy level or filter. |
| `data[].id` | Unique topic identifier string used in topic filter parameters across related endpoints. |
| `data[].name` | Human-readable display name of the topic. |
| `data[].slug` | URL-safe slug representing the topic name. |
| `data[].ancestry_path` | Hashed string identifying the specific hierarchical path of the topic in the tree. |
| `cursor` | Opaque cursor string to pass into subsequent page requests; null if there are no more pages. |
| `has_more` | Boolean indicating whether more topic records are available beyond the current page. |

### Notes

- To retrieve root topics, leave `parent_id` empty; to drill down, pass a topic ID, slug, or path hash to `parent_id`.
- Pagination uses the opaque `cursor` parameter; pass the same filter arguments alongside the cursor when requesting the next page.
- The returned topic `id` strings can be used directly in endpoints like [particle/podcasts-search](/apis/particle/podcasts-search) and [particle/podcasts-list](/apis/particle/podcasts-list).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-topics.json`](../../../catalog/models/particle/entities-topics.json) · Store page: https://www.sandbase.ai/model/particle/entities-topics
