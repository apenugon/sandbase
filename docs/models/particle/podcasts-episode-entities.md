# Particle Podcasts Episode Entities API: pricing, parameters and code examples

`particle/podcasts-episode-entities` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-episode-entities#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use for what an episode was about in named things: the companies, people and products it discussed, ranked by salience.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-episode-entities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-episode-entities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-entities", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-entities', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-episode-entities", {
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
	result, err := c.Run(ctx, "particle/podcasts-episode-entities", sandbase.Params{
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

Same call via the path form: `POST /v1/api/particle/podcasts-episode-entities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Returns knowledge-graph entities mentioned within a specific podcast episode, including people, companies, and organizations. Each entity entry includes occurrence counts, textual mention variants, metadata, and a relative salience score. Requests require an episode ID or slug.

### Use cases

- Identify the primary subjects and organizations discussed across an episode.
- Rank mentioned entities by importance using their salience score.
- Extract associated company domains and Wikipedia links for mentioned entities.
- Map spoken name variations to canonical knowledge-graph identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-entities" \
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
      "entity": {
        "company": {
          "domain": "arsenal.com",
          "id": "6MHrlNAp3VuEZMcPTvJc98"
        },
        "description": "Football club",
        "id": "z8hCdoAk1",
        "image_url": "https://cdn.particle.pro/url/media/kge/m/0xbm/a8c274f0b3e678b3651c63a635a633d549cb76f57af8f7605cf0f411d358a706",
        "name": "Arsenal F.C.",
        "slug": "arsenal-f-c",
        "type": {
          "name": "Sports Team",
          "slug": "sports-team"
        },
        "wikipedia_url": "https://en.wikipedia.org/wiki/Arsenal_F.C."
      },
      "mention_variants": [
        "Arsenal"
      ],
      "occurrences": 25,
      "salience": 0.9871794871794872
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].entity.id` | Unique identifier for the knowledge-graph entity. |
| `data[].entity.name` | Canonical display name of the entity. |
| `data[].entity.type.name` | Classification category of the entity, such as Person or Sports Team. |
| `data[].entity.company.domain` | Official web domain associated with the entity if it is a company or organization. |
| `data[].entity.wikipedia_url` | Direct URL to the Wikipedia entry for the entity. |
| `data[].mention_variants[]` | Array of specific text names or variations used to reference the entity during the episode. |
| `data[].occurrences` | Total count of times the entity was mentioned during the episode. |
| `data[].salience` | Relevance score between 0 and 1 indicating the prominence of the entity in the episode. |
| `has_more` | Boolean flag indicating whether additional entity records remain to be fetched. |

### Notes

- Pass an episode ID or slug in the `id` field; podcast show slugs are not accepted.
- Omit the `limit` parameter to retrieve all detected entities at once, or provide `limit` and `cursor` to page through results.
- To locate timestamped positions where each entity appears in the dialogue, use [particle/podcasts-transcript-mentions](/apis/particle/podcasts-transcript-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-entities.json`](../../../catalog/models/particle/podcasts-episode-entities.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-entities
