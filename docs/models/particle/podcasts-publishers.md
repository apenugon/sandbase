# Particle Podcasts Publishers API: pricing, parameters and code examples

`particle/podcasts-publishers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-publishers#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to find a network's slug by name before asking about its shows, advertising, bias or suitability.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-publishers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-publishers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-publishers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-publishers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-publishers", {});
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
	result, err := c.Run(ctx, "particle/podcasts-publishers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-publishers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive substring of the publisher's name or slug; an exact name match sorts first.  |
| `sort` | string |  | podcast_count ranks by catalogue size (default); name is alphabetical.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Publishers API returns a list of podcast networks and publishers along with their catalog sizes and identifiers. It accepts optional filters to search publisher names or slugs, adjust result sorting, set page limits, and paginate through records. By default, results are ordered from largest podcast catalog to smallest.

### Use cases

- Look up a publisher's slug by name to query its catalog in other network-level endpoints.
- Rank and discover the largest podcast networks based on total show counts.
- Search for specific podcast networks using case-insensitive partial name matches.
- Build a directory of podcast publishers with pagination support.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-publishers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Case-insensitive substring of the publisher's name or slug; an exact name match sorts first. |
| `sort` | string | No | podcast_count ranks by catalogue size (default); name is alphabetical. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "id": "bvj125PtZl0wGlioOSGOS",
      "name": "iHeartPodcasts",
      "podcast_count": 497,
      "slug": "iheartpodcasts"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to fetch the subsequent page of publisher records. |
| `has_more` | A boolean indicating whether additional publisher records exist beyond the current page. |
| `data[]` | A list of publisher objects returned for the query. |
| `data[].id` | The unique alphanumeric identifier for the podcast publisher. |
| `data[].name` | The display name of the podcast network or publisher. |
| `data[].podcast_count` | The total number of podcast shows associated with this publisher. |
| `data[].slug` | The URL-safe string identifier used to reference the publisher in subsequent requests. |

### Notes

- Pagination uses an opaque `cursor` string; pass the cursor token from the previous response alongside the original filter parameters to retrieve the next page.
- The `sort` parameter defaults to `podcast_count` for catalog size ranking, but can be set to `name` for alphabetical ordering.
- The `q` parameter accepts case-insensitive partial strings, with exact publisher name matches automatically sorted first.
- Use the returned `slug` to retrieve detailed catalog data via [particle/podcasts-publisher-shows](/apis/particle/podcasts-publisher-shows) or profile details via [particle/podcasts-publisher](/apis/particle/podcasts-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-publishers.json`](../../../catalog/models/particle/podcasts-publishers.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-publishers
