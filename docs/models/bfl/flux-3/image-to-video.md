# Flux 3 Image to Video API: pricing, parameters and code examples

`bfl/flux-3/image-to-video` · video generation model · BFL · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bfl.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3%2Fimage-to-video#inspect)

**Price:** $0.85–$2.9 per run in these examples (actual price may fall outside this range) · **Modes:** async

Flux 3 Image to Video by BFL animates a first-frame image into a 5 to 20 second clip from a text prompt, at 720p or 1080p in 7 aspect ratios from 21:9 to 9:16, with optional native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="720p" | 0.85 |
| duration=5, resolution="1080p" | 1.45 |
| duration=6, resolution="720p" | 1.02 |
| duration=6, resolution="1080p" | 1.74 |
| duration=7, resolution="720p" | 1.19 |
| duration=7, resolution="1080p" | 2.03 |
| duration=8, resolution="720p" | 1.36 |
| duration=8, resolution="1080p" | 2.32 |
| duration=9, resolution="720p" | 1.53 |
| duration=9, resolution="1080p" | 2.61 |
| duration=10, resolution="720p" | 1.7 |
| duration=10, resolution="1080p" | 2.9 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "720p") == "1080p" ? 0.29 : 0.17)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bfl%2Fflux-3%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bfl%2Fflux-3%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bfl/flux-3/image-to-video", "image": "https://static.sandbase.ai/examples/e2d99f26-4a12-4fa4-86ea-c78e800253b8/input/2c275b89-158f-4811-8faa-15d35da36326.png", "prompt": "a red panda walking along a mossy log"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bfl/flux-3/image-to-video', {'image': 'https://static.sandbase.ai/examples/e2d99f26-4a12-4fa4-86ea-c78e800253b8/input/2c275b89-158f-4811-8faa-15d35da36326.png', 'prompt': 'a red panda walking along a mossy log'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bfl/flux-3/image-to-video", {
  "image": "https://static.sandbase.ai/examples/e2d99f26-4a12-4fa4-86ea-c78e800253b8/input/2c275b89-158f-4811-8faa-15d35da36326.png",
  "prompt": "a red panda walking along a mossy log"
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
	result, err := c.Run(ctx, "bfl/flux-3/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/e2d99f26-4a12-4fa4-86ea-c78e800253b8/input/2c275b89-158f-4811-8faa-15d35da36326.png",
		"prompt": "a red panda walking along a mossy log",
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
| `image` | string | yes | URL of the image the video starts from (PNG, JPEG, or WebP).  |
| `prompt` | string | yes | The text prompt describing the video you want to generate.  |
| `duration` | integer |  | Video duration in seconds (5-20). one of: `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16` …; default `5` |
| `resolution` | string |  | Resolution of the generated video. one of: `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Follows the input when omitted. one of: `21:9`, `2:1`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |
| `generate_audio` | boolean |  | Whether to generate audio for the video. default `true` |

## Details

FLUX 3 image-to-video: 5–20 second clips with optional native audio at 720p or 1080p.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `duration` | 5–20 | 5 | Output length in seconds. |
| `generate_audio` | boolean | true | Native audio. Same price on or off. |
| `aspect_ratio` | `21:9` / `2:1` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | — | Output frame shape. |

### Billing

You pay for output seconds: $0.17 at 720p and $0.29 at 1080p.

| Output | 720p | 1080p |
|---|---|---|
| 5s (default) | $0.85 | $1.45 |
| 10s | $1.70 | $2.90 |
| 20s | $3.40 | $5.80 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### Limits

- Clips are 5–20 seconds.

### Also on SandBase

Other FLUX 3 endpoints: [`bfl/flux-3/text-to-image`](text-to-image.md), [`bfl/flux-3/edit`](edit.md), [`bfl/flux-3/text-to-video`](text-to-video.md).

---
Machine-readable: [`catalog/models/bfl/flux-3/image-to-video.json`](../../../../catalog/models/bfl/flux-3/image-to-video.json) · Store page: https://www.sandbase.ai/model/bfl/flux-3/image-to-video
