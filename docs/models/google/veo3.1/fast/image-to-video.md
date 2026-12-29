# Veo 3.1 Fast Image to Video API: pricing, parameters and code examples

`google/veo3.1/fast/image-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/google.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fveo3.1%2Ffast%2Fimage-to-video#inspect)

**Price:** $0.32–$2.4 per run in these examples (actual price may fall outside this range) · **Modes:** async

Veo 3.1 Fast Image to Video by Google, the faster Veo 3.1 tier, animates a first-frame image into a 4, 6, or 8 second clip from a text prompt, at 720p, 1080p, or 4K with optional native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, generate_audio=false, resolution="720p" | 0.32 |
| duration=4, generate_audio=false, resolution="1080p" | 0.4 |
| duration=4, generate_audio=false, resolution="4k" | 1 |
| duration=4, generate_audio=true, resolution="720p" | 0.4 |
| duration=4, generate_audio=true, resolution="1080p" | 0.48 |
| duration=4, generate_audio=true, resolution="4k" | 1.2 |
| duration=6, generate_audio=false, resolution="720p" | 0.48 |
| duration=6, generate_audio=false, resolution="1080p" | 0.6 |
| duration=6, generate_audio=false, resolution="4k" | 1.5 |
| duration=6, generate_audio=true, resolution="720p" | 0.6 |
| duration=6, generate_audio=true, resolution="1080p" | 0.72 |
| duration=6, generate_audio=true, resolution="4k" | 1.8 |
| duration=8, generate_audio=false, resolution="720p" | 0.64 |
| duration=8, generate_audio=false, resolution="1080p" | 0.8 |
| duration=8, generate_audio=false, resolution="4k" | 2 |
| duration=8, generate_audio=true, resolution="720p" | 0.8 |
| duration=8, generate_audio=true, resolution="1080p" | 0.96 |
| duration=8, generate_audio=true, resolution="4k" | 2.4 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "720p" ? ((params.generate_audio ?? true) ? 0.10 : 0.08) : (params.resolution ?? "720p") == "1080p" ? ((params.generate_audio ?? true) ? 0.12 : 0.10) : (params.resolution ?? "720p") == "4k" ? ((params.generate_audio ?? true) ? 0.30 : 0.25) : (0 / 0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Ffast%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Ffast%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/veo3.1/fast/image-to-video", "aspect_ratio": "9:16", "duration": 4, "generate_audio": false, "image": "https://static.sandbase.ai/examples/cac28467-db0e-44b7-aca1-ea03b48f1a89/input/50767ae5-b17e-4133-8676-e16515ed224e.jpg", "negative_prompt": "blurry, distorted skis", "prompt": "The skier glides toward the camera with smooth double-pole strokes, puffs of breath in the cold air, snow falling from a branch.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/veo3.1/fast/image-to-video', {'aspect_ratio': '9:16', 'duration': 4, 'generate_audio': False, 'image': 'https://static.sandbase.ai/examples/cac28467-db0e-44b7-aca1-ea03b48f1a89/input/50767ae5-b17e-4133-8676-e16515ed224e.jpg', 'negative_prompt': 'blurry, distorted skis', 'prompt': 'The skier glides toward the camera with smooth double-pole strokes, puffs of breath in the cold air, snow falling from a branch.', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/veo3.1/fast/image-to-video", {
  "aspect_ratio": "9:16",
  "duration": 4,
  "generate_audio": false,
  "image": "https://static.sandbase.ai/examples/cac28467-db0e-44b7-aca1-ea03b48f1a89/input/50767ae5-b17e-4133-8676-e16515ed224e.jpg",
  "negative_prompt": "blurry, distorted skis",
  "prompt": "The skier glides toward the camera with smooth double-pole strokes, puffs of breath in the cold air, snow falling from a branch.",
  "resolution": "720p"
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
	result, err := c.Run(ctx, "google/veo3.1/fast/image-to-video", sandbase.Params{
		"aspect_ratio": "9:16",
		"duration": 4,
		"generate_audio": false,
		"image": "https://static.sandbase.ai/examples/cac28467-db0e-44b7-aca1-ea03b48f1a89/input/50767ae5-b17e-4133-8676-e16515ed224e.jpg",
		"negative_prompt": "blurry, distorted skis",
		"prompt": "The skier glides toward the camera with smooth double-pole strokes, puffs of breath in the cold air, snow falling from a branch.",
		"resolution": "720p",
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
| `prompt` | string | yes | The text prompt describing the video you want to generate  |
| `duration` | integer |  | Duration of the generated video in seconds. one of: `4`, `6`, `8`; default `8` |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input image. one of: `16:9`, `9:16` |
| `generate_audio` | boolean |  | Generate synchronized audio. Videos without audio are cheaper. default `true` |
| `negative_prompt` | string |  | What to avoid in the video.  |

## Details

Veo 3.1 Fast image-to-video, the faster, lower-cost Veo 3.1 tier. `image` becomes the first frame and the prompt directs motion, camera, and sound for a 4–8 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `duration` | 4 / 6 / 8 | 8 | Output length in seconds. |
| `resolution` | `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` | — | Output frame shape. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects; turning it off lowers the rate. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer 0–4294967295 | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds, Google's list price. With audio: $0.10 at 720p, $0.12 at 1080p, $0.30 at 4k. Without audio: $0.08 / $0.10 / $0.25 respectively.

| Output | 720p | 1080p | 4k |
|---|---|---|---|
| 4s with audio | $0.40 | $0.48 | $1.20 |
| 6s with audio | $0.60 | $0.72 | $1.80 |
| 8s with audio (default) | $0.80 | $0.96 | $2.40 |
| 8s without audio | $0.64 | $0.80 | $2.00 |

Failed runs are not charged.

### Prompting

- Describe what moves and what the audio should be, not what is already visible.
- Match `aspect_ratio` to the input image.

### Limits

- One input image; use first-last-frame-to-video to control the ending.
- Use Veo 3.1 for the highest quality.

### Also on SandBase

Other Veo 3.1 Fast endpoints: [`google/veo3.1/fast/text-to-video`](text-to-video.md), [`google/veo3.1/fast/first-last-frame-to-video`](first-last-frame-to-video.md), [`google/veo3.1/fast/reference-to-video`](reference-to-video.md), [`google/veo3.1/fast/video-extend`](video-extend.md), [`google/veo3.1/text-to-video`](../text-to-video.md), [`google/veo3.1/lite/text-to-video`](../lite/text-to-video.md).

---
Machine-readable: [`catalog/models/google/veo3.1/fast/image-to-video.json`](../../../../../catalog/models/google/veo3.1/fast/image-to-video.json) · Store page: https://www.sandbase.ai/model/google/veo3.1/fast/image-to-video
