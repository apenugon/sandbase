# Particle Podcasts Topics API: pricing, parameters and code examples

`particle/podcasts-topics` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-topics#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to see which subject areas have the most shows.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-topics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-topics', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-topics", {});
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
	result, err := c.Run(ctx, "particle/podcasts-topics", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Topics API returns top-level podcast topics sorted by show volume. It accepts optional pagination parameters, including a record limit and an opaque cursor to retrieve subsequent pages.

### Use cases

- Identify which broad subject categories contain the highest volume of podcast shows.
- Populate high-level category navigation menus in podcast directories and listening apps.
- Retrieve topic identifiers to filter show listings in downstream endpoints.
- Track and compare overall catalog distributions across major podcast genres.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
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
      "podcast_count": 108480,
      "slug": "society"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional pages of topics are available. |
| `data[]` | A list of top-level podcast topic records ordered by podcast count. |
| `data[].id` | The unique identifier for the topic. |
| `data[].name` | The display name of the topic category. |
| `data[].slug` | A URL-friendly, lowercase string representation of the topic name. |
| `data[].podcast_count` | The total integer count of podcast shows associated with the topic. |
| `data[].ancestry_path` | An internal hierarchical path string representing the topic's taxonomy node. |

### Notes

- Pagination is handled using the `limit` integer and the opaque `cursor` string returned in previous responses.
- Omit the `cursor` parameter on the initial request, but keep any other parameters consistent when paginating.
- For the full hierarchical taxonomy beyond top-level topics, use [particle/entities-topics](/apis/particle/entities-topics).
- To list specific podcast shows assigned to a retrieved `id`, query [particle/podcasts-list](/apis/particle/podcasts-list) with the `topic_id` parameter.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-topics.json`](../../../catalog/models/particle/podcasts-topics.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-topics
