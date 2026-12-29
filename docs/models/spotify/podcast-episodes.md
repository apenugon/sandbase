# Spotify Podcast Episodes API: pricing, parameters and code examples

`spotify/podcast-episodes` · data API · Spotify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/spotify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=spotify%2Fpodcast-episodes#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

List a Spotify podcast show's episodes with titles, durations, descriptions, and release dates by show URL or ID.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fpodcast-episodes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fpodcast-episodes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/podcast-episodes", "url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('spotify/podcast-episodes', {'url': 'https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("spotify/podcast-episodes", {
  "url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk"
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
	result, err := c.Run(ctx, "spotify/podcast-episodes", sandbase.Params{
		"url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/spotify/podcast-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Spotify podcast show ID (alternative to url).  |
| `url` | string |  | Spotify podcast show URL (e.g. https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk).  |
| `cursor` | string |  | Pagination cursor from a previous response for subsequent pages.  |

## Details

List a Spotify podcast show's episodes with titles, durations, descriptions, and release dates by show URL or ID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "spotify/podcast-episodes", "url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk"}'
```

The result is returned in `outputs[0].data`. Lookups that find nothing fail with a not-found error.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Pagination cursor from a previous response for subsequent pages. |
| `id` | string | No | Spotify podcast show ID (alternative to url). |
| `url` | string | No | Spotify podcast show URL (e.g. https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk). |

### Pricing

Billed at the actual cost of each call, about $0.0012 per request. A call can cost more when the first data source fails and another one answers. Failed calls and lookups that find nothing are not charged.

---
Machine-readable: [`catalog/models/spotify/podcast-episodes.json`](../../../catalog/models/spotify/podcast-episodes.json) · Store page: https://www.sandbase.ai/model/spotify/podcast-episodes
