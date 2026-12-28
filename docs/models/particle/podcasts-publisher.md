# Particle Podcasts Publisher API: pricing, parameters and code examples

`particle/podcasts-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-publisher#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to go from a show's publisher reference to the network record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-publisher#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-publisher#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-publisher", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-publisher', {'id': 'iheartpodcasts'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-publisher", {
  "id": "iheartpodcasts"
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
	result, err := c.Run(ctx, "particle/podcasts-publisher", sandbase.Params{
		"id": "iheartpodcasts",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

The Particle Podcasts Publisher API returns profile and catalogue size information for a single podcast publisher or network. It requires either the unique publisher identifier or the publisher slug as input.

### Use cases

- Resolve a publisher reference from a podcast show object to a verified network record.
- Verify the total catalogue size and active podcast count managed by a network.
- Convert human-readable publisher slugs into stable internal publisher IDs.
- Validate publisher naming and metadata before querying network-wide shows or analytics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "iheartpodcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "bvj125PtZl0wGlioOSGOS",
  "name": "iHeartPodcasts",
  "podcast_count": 498,
  "slug": "iheartpodcasts"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique alphanumeric identifier assigned to the podcast publisher. |
| `name` | The formal display name of the podcast publisher or network. |
| `podcast_count` | The total number of podcast shows associated with this publisher in the catalogue. |
| `slug` | The URL-safe slug string representing the publisher. |

### Notes

- The request parameter `id` accepts either the publisher's alphanumeric ID or its URL slug (e.g., 'iheartpodcasts').
- To retrieve the individual shows owned by this network, pass the publisher identifier to [particle/podcasts-publisher-shows](/apis/particle/podcasts-publisher-shows).
- For network-level advertising analysis, use [particle/advertising-publisher](/apis/particle/advertising-publisher).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-publisher.json`](../../../catalog/models/particle/podcasts-publisher.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-publisher
