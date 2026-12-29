# Veo 3.1 Lite Image to Video API: pricing, parameters and code examples

`google/veo3.1/lite/image-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/google.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fveo3.1%2Flite%2Fimage-to-video#inspect)

**Price:** $0.12–$0.64 per run in these examples (actual price may fall outside this range) · **Modes:** async

Veo3.1 Lite by Google - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement, and optional audio generation.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, generate_audio=false, resolution="720p" | 0.12 |
| duration=4, generate_audio=false, resolution="1080p" | 0.2 |
| duration=4, generate_audio=true, resolution="720p" | 0.2 |
| duration=4, generate_audio=true, resolution="1080p" | 0.32 |
| duration=6, generate_audio=false, resolution="720p" | 0.18 |
| duration=6, generate_audio=false, resolution="1080p" | 0.3 |
| duration=6, generate_audio=true, resolution="720p" | 0.3 |
| duration=6, generate_audio=true, resolution="1080p" | 0.48 |
| duration=8, generate_audio=false, resolution="720p" | 0.24 |
| duration=8, generate_audio=false, resolution="1080p" | 0.4 |
| duration=8, generate_audio=true, resolution="720p" | 0.4 |
| duration=8, generate_audio=true, resolution="1080p" | 0.64 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "720p" ? ((params.generate_audio ?? true) ? 0.05 : 0.03) : (params.resolution ?? "720p") == "1080p" ? ((params.generate_audio ?? true) ? 0.08 : 0.05) : (0 / 0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Flite%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Flite%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/veo3.1/lite/image-to-video", "duration": 4, "generate_audio": false, "image": "https://static.sandbase.ai/examples/3c64c6a8-30dc-496a-b4cb-78a11e0c508f/input/6fd85abc-f421-4cd1-b0a3-a96cd7b8cbbd.png", "prompt": "The lantern sways in the wind"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/veo3.1/lite/image-to-video', {'duration': 4, 'generate_audio': False, 'image': 'https://static.sandbase.ai/examples/3c64c6a8-30dc-496a-b4cb-78a11e0c508f/input/6fd85abc-f421-4cd1-b0a3-a96cd7b8cbbd.png', 'prompt': 'The lantern sways in the wind'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/veo3.1/lite/image-to-video", {
  "duration": 4,
  "generate_audio": false,
  "image": "https://static.sandbase.ai/examples/3c64c6a8-30dc-496a-b4cb-78a11e0c508f/input/6fd85abc-f421-4cd1-b0a3-a96cd7b8cbbd.png",
  "prompt": "The lantern sways in the wind"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "google/veo3.1/lite/image-to-video", sandbase.Params{
		"duration": 4,
		"generate_audio": false,
		"image": "https://static.sandbase.ai/examples/3c64c6a8-30dc-496a-b4cb-78a11e0c508f/input/6fd85abc-f421-4cd1-b0a3-a96cd7b8cbbd.png",
		"prompt": "The lantern sways in the wind",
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
| `seed` | integer |  | Random seed for more reproducible results. range 0–4294967295 |
| `image` | string | yes | First frame of the video. 720p or higher in 16:9 or 9:16 works best.  |
| `prompt` | string | yes | The text prompt describing how the image should be animated  |
| `duration` | integer |  | Duration of the generated video in seconds. one of: `4`, `6`, `8`; default `8` |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input image. one of: `16:9`, `9:16` |
| `generate_audio` | boolean |  | Generate synchronized audio. Videos without audio are cheaper. default `true` |
| `negative_prompt` | string |  | What to avoid in the video.  |

## Details

Veo 3.1 Lite image-to-video, the lowest-cost Veo 3.1 tier for high-volume drafts. `image` becomes the first frame and the prompt directs motion, camera, and sound for a 4–8 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `duration` | 4 / 6 / 8 | 8 | Output length in seconds. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` | — | Output frame shape. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects; turning it off lowers the rate. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer 0–4294967295 | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds, Google's list price. With audio: $0.05 at 720p, $0.08 at 1080p. Without audio: $0.03 / $0.05 respectively.

| Output | 720p | 1080p |
|---|---|---|
| 4s with audio | $0.20 | $0.32 |
| 6s with audio | $0.30 | $0.48 |
| 8s with audio (default) | $0.40 | $0.64 |
| 8s without audio | $0.24 | $0.40 |

Failed runs are not charged.

### Prompting

- Describe what moves and what the audio should be, not what is already visible.
- Match `aspect_ratio` to the input image.

### Limits

- One input image; use first-last-frame-to-video to control the ending.
- No 4K on this tier.

### Also on SandBase

Other Veo 3.1 Lite endpoints: [`google/veo3.1/lite/text-to-video`](text-to-video.md), [`google/veo3.1/lite/first-last-frame-to-video`](first-last-frame-to-video.md), [`google/veo3.1/text-to-video`](../text-to-video.md), [`google/veo3.1/fast/text-to-video`](../fast/text-to-video.md).

---
Machine-readable: [`catalog/models/google/veo3.1/lite/image-to-video.json`](../../../../../catalog/models/google/veo3.1/lite/image-to-video.json) · Store page: https://www.sandbase.ai/model/google/veo3.1/lite/image-to-video
