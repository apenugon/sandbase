# Particle Podcasts Show External Links API: pricing, parameters and code examples

`particle/podcasts-show-external-links` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-show-external-links#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to get a show's Apple, Spotify or YouTube ids and links, its social handles, or its website.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-show-external-links#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-show-external-links#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-external-links", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-external-links', {'id': 'the-daily'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-show-external-links", {
  "id": "the-daily"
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
	result, err := c.Run(ctx, "particle/podcasts-show-external-links", sandbase.Params{
		"id": "the-daily",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-external-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Podcasts Show External Links API returns third-party links, directory identifiers, and social channels associated with a given podcast. It requires a podcast identifier, which can be an official slug, a Particle ID, or an Apple collection ID. Optional parameters allow paging through results and limiting result counts.

### Use cases

- Retrieve direct streaming links for platforms like Apple Podcasts, Spotify, and Amazon Music to embed on a show page.
- Collect platform-native IDs across directories to map podcast listings to external catalog databases.
- Extract official social profile handles and websites associated with a podcast.
- Resolve a show's external platform listings before querying other third-party APIs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-external-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "identifier": "65957f22-45da-431f-8090-83fae75e505a",
      "platform": {
        "display_name": "Amazon Music",
        "name": "amazon_music",
        "type": "music_service"
      },
      "url": "https://music.amazon.com/podcasts/65957f22-45da-431f-8090-83fae75e505a"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | List of external profile, directory, and streaming platform records for the podcast. |
| `data[].identifier` | The platform-specific unique identifier or ID string for the podcast on that service. |
| `data[].platform.display_name` | Human-readable label of the destination platform, such as 'Apple Podcasts' or 'Amazon Music'. |
| `data[].platform.name` | Machine-readable platform key, such as 'apple' or 'amazon_music'. |
| `data[].platform.type` | Category classification for the destination service, such as 'podcast_directory' or 'music_service'. |
| `data[].url` | Fully resolved web URL pointing to the show's profile or listing on the external platform. |
| `has_more` | Boolean flag indicating whether additional pages of external links are available. |

### Notes

- The 'id' parameter accepts a verified slug, Particle ID, or numeric Apple collection ID; manually constructed slugs return a 404.
- Pagination is handled via an opaque 'cursor' string along with an optional 'limit' integer.
- To resolve a third-party directory ID back into a podcast record, use [particle/podcasts-lookup](/apis/particle/podcasts-lookup).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-external-links.json`](../../../catalog/models/particle/podcasts-show-external-links.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-external-links
