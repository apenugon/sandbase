# Particle Podcasts Episode Topics API: pricing, parameters and code examples

`particle/podcasts-episode-topics` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-episode-topics#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to classify an episode by subject area, or to pick up a topic_id for filtering shows and episodes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-episode-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-episode-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-topics", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-topics', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-episode-topics", {
  "id": "3YghED6frj1YbGrSP9GfGl"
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
	result, err := c.Run(ctx, "particle/podcasts-episode-topics", sandbase.Params{
		"id": "3YghED6frj1YbGrSP9GfGl",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Episode Topics API returns taxonomy topics assigned to a specific podcast episode, including category hierarchy and unique identifiers. It requires an episode ID or slug as an input parameter. Optional parameters allow pagination using a record limit and cursor.

### Use cases

- Tag and classify podcast episodes automatically by subject matter in a content management system.
- Extract topic IDs to filter related content in [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Display hierarchical category breadcrumbs on an episode details page.
- Analyze common thematic categories discussed across specific podcast episodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "ancestry": "Media > Sports media",
      "ancestry_path": "cbYxV4FmcYzPX5s",
      "id": "1A0EgxKI8gZ2PM",
      "name": "Football commentary",
      "slug": "media/sports-media/football-commentary"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | A list of taxonomy topic records assigned to the specified podcast episode. |
| `data[].ancestry` | Human-readable parent category hierarchy delimited by ' > '. |
| `data[].ancestry_path` | Opaque identifier path representing the ancestral category tree. |
| `data[].id` | Unique alphanumeric identifier for the topic taxonomy node. |
| `data[].name` | Display name of the assigned topic. |
| `data[].slug` | URL-friendly path string representing the full topic hierarchy. |
| `has_more` | Boolean indicating whether additional topic records are available on subsequent pages. |

### Notes

- The 'id' parameter must be an episode ID or slug (such as an 'id' from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search)); podcast show slugs are not accepted.
- Omit the 'limit' parameter to return all assigned topics in a single response.
- Paginate large result sets by supplying the opaque 'cursor' string along with matching filter parameters.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-topics.json`](../../../catalog/models/particle/podcasts-episode-topics.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-topics
