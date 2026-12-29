# PixVerse V5.5 Effects API: pricing, parameters and code examples

`pixverse/v5.5/effects` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/pixverse.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fv5.5%2Feffects#inspect)

**Price:** $0.2–$1.1726 per run in these examples (actual price may fall outside this range) · **Modes:** async

PixVerse V5.5 effects turns a photo into a 5, 8 or 10 second clip using one of 99 preset effect templates, at 360p to 1080p.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.2 |
| duration=5, resolution="540p" | 0.2 |
| duration=5, resolution="720p" | 0.267 |
| duration=5, resolution="1080p" | 0.533 |
| duration=8, resolution="360p" | 0.4 |
| duration=8, resolution="540p" | 0.4 |
| duration=8, resolution="720p" | 0.534 |
| duration=8, resolution="1080p" | 1.066 |
| duration=10, resolution="360p" | 0.44 |
| duration=10, resolution="540p" | 0.44 |
| duration=10, resolution="720p" | 0.5874 |
| duration=10, resolution="1080p" | 1.1726 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.533 : (params.resolution ?? "720p") == "720p" ? 0.267 : 0.20) * ((params.duration ?? 5) == 10 ? 2.2 : (params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv5.5%2Feffects#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv5.5%2Feffects#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v5.5/effects", "effect": "Holy Wings", "image": "https://static.sandbase.ai/examples/36da567c-cde3-4a02-a24a-a50bf4a188f5/input/2c0e42f3-2370-4dd7-84e9-86d94b543ad6.jpg"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v5.5/effects', {'effect': 'Holy Wings', 'image': 'https://static.sandbase.ai/examples/36da567c-cde3-4a02-a24a-a50bf4a188f5/input/2c0e42f3-2370-4dd7-84e9-86d94b543ad6.jpg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/v5.5/effects", {
  "effect": "Holy Wings",
  "image": "https://static.sandbase.ai/examples/36da567c-cde3-4a02-a24a-a50bf4a188f5/input/2c0e42f3-2370-4dd7-84e9-86d94b543ad6.jpg"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "pixverse/v5.5/effects", sandbase.Params{
		"effect": "Holy Wings",
		"image": "https://static.sandbase.ai/examples/36da567c-cde3-4a02-a24a-a50bf4a188f5/input/2c0e42f3-2370-4dd7-84e9-86d94b543ad6.jpg",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string | yes | Optional URL of the image to use as the first frame. If not provided, generates from text  |
| `effect` | string | yes | The effect to apply to the video one of: `Kiss Me AI`, `Kiss`, `Muscle Surge`, `Warmth of Jesus`, `Anything, Robot`, `The Tiger Touch`, `Hug`, `Holy Wings`, `Microwave`, `Zombie Mode`, `Squid Game`, `Baby Face` … |
| `duration` | integer |  | The duration of the generated video in seconds one of: `5`, `8`, `10`; default `5` |
| `resolution` | string |  | The resolution of the generated video. one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |

## Details

PixVerse V5.5 effects turns a photo into a 5, 8 or 10 second clip using one of 99 preset effect templates, at 360p to 1080p.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Photo of the subject. JPEG, PNG, or WebP URL. |
| `effect` | string, 99 options, required | — | Effect template name. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` / `10` | 5 | Output length in seconds. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.20 | $0.20 | $0.267 | $0.533 |
| 8s | $0.40 | $0.40 | $0.534 | $1.066 |
| 10s | $0.44 | $0.44 | $0.587 | — |
1080p supports up to 8 seconds.
Failed runs are not charged.
### Prompting
- Use a clear, front-facing photo of the subject; the effect template drives the motion.
### Also on SandBase
Related: [`pixverse/v5.5/image-to-video`](image-to-video.md), [`pixverse/v5.5/text-to-video`](text-to-video.md), [`pixverse/v5.5/transition`](transition.md), [`pixverse/v6/image-to-video`](../v6/image-to-video.md), [`pixverse/v6/text-to-video`](../v6/text-to-video.md).

---
Machine-readable: [`catalog/models/pixverse/v5.5/effects.json`](../../../../catalog/models/pixverse/v5.5/effects.json) · Store page: https://www.sandbase.ai/model/pixverse/v5.5/effects
