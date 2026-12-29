# Veo 3.1 First-Last Frame to Video API: pricing, parameters and code examples

`google/veo3.1/first-last-frame-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/google.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fveo3.1%2Ffirst-last-frame-to-video#inspect)

**Price:** $0.8–$4.8 per run in these examples (actual price may fall outside this range) · **Modes:** async

Veo3.1 First Last Frame To Video by Google - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement, and optional audio generation.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=4, generate_audio=false, resolution="720p" | 0.8 |
| duration=4, generate_audio=false, resolution="1080p" | 0.8 |
| duration=4, generate_audio=false, resolution="4k" | 1.6 |
| duration=4, generate_audio=true, resolution="720p" | 1.6 |
| duration=4, generate_audio=true, resolution="1080p" | 1.6 |
| duration=4, generate_audio=true, resolution="4k" | 2.4 |
| duration=6, generate_audio=false, resolution="720p" | 1.2 |
| duration=6, generate_audio=false, resolution="1080p" | 1.2 |
| duration=6, generate_audio=false, resolution="4k" | 2.4 |
| duration=6, generate_audio=true, resolution="720p" | 2.4 |
| duration=6, generate_audio=true, resolution="1080p" | 2.4 |
| duration=6, generate_audio=true, resolution="4k" | 3.6 |
| duration=8, generate_audio=false, resolution="720p" | 1.6 |
| duration=8, generate_audio=false, resolution="1080p" | 1.6 |
| duration=8, generate_audio=false, resolution="4k" | 3.2 |
| duration=8, generate_audio=true, resolution="720p" | 3.2 |
| duration=8, generate_audio=true, resolution="1080p" | 3.2 |
| duration=8, generate_audio=true, resolution="4k" | 4.8 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "720p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "1080p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "4k" ? ((params.generate_audio ?? true) ? 0.60 : 0.40) : (0 / 0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Ffirst-last-frame-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Ffirst-last-frame-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/veo3.1/first-last-frame-to-video", "duration": 8, "end_image": "https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/dbe1c14e-f2e9-4de5-a1f7-d639c5fde932.jpg", "generate_audio": true, "image": "https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/84a21f7e-4a5d-452f-a37a-e1a32fa9474e.jpg", "negative_prompt": "people, text", "prompt": "The seasons turn in one continuous shot: grass yellows, leaves blow past, first snow falls and buries the meadow until evening lights glow in the windows. Wind, cowbells fading, then hushed snowfall.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/veo3.1/first-last-frame-to-video', {'duration': 8, 'end_image': 'https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/dbe1c14e-f2e9-4de5-a1f7-d639c5fde932.jpg', 'generate_audio': True, 'image': 'https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/84a21f7e-4a5d-452f-a37a-e1a32fa9474e.jpg', 'negative_prompt': 'people, text', 'prompt': 'The seasons turn in one continuous shot: grass yellows, leaves blow past, first snow falls and buries the meadow until evening lights glow in the windows. Wind, cowbells fading, then hushed snowfall.', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/veo3.1/first-last-frame-to-video", {
  "duration": 8,
  "end_image": "https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/dbe1c14e-f2e9-4de5-a1f7-d639c5fde932.jpg",
  "generate_audio": true,
  "image": "https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/84a21f7e-4a5d-452f-a37a-e1a32fa9474e.jpg",
  "negative_prompt": "people, text",
  "prompt": "The seasons turn in one continuous shot: grass yellows, leaves blow past, first snow falls and buries the meadow until evening lights glow in the windows. Wind, cowbells fading, then hushed snowfall.",
  "resolution": "720p"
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
	result, err := c.Run(ctx, "google/veo3.1/first-last-frame-to-video", sandbase.Params{
		"duration": 8,
		"end_image": "https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/dbe1c14e-f2e9-4de5-a1f7-d639c5fde932.jpg",
		"generate_audio": true,
		"image": "https://static.sandbase.ai/examples/59af3541-5dcc-43b7-b2f7-3dae08fda13e/input/84a21f7e-4a5d-452f-a37a-e1a32fa9474e.jpg",
		"negative_prompt": "people, text",
		"prompt": "The seasons turn in one continuous shot: grass yellows, leaves blow past, first snow falls and buries the meadow until evening lights glow in the windows. Wind, cowbells fading, then hushed snowfall.",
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
| `end_image` | string | yes | Last frame of the video.  |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input image. one of: `16:9`, `9:16` |
| `generate_audio` | boolean |  | Generate synchronized audio. Videos without audio are cheaper. default `true` |
| `negative_prompt` | string |  | What to avoid in the video.  |

## Details

Veo 3.1 with first and last frame control: send a start image and an end image and Veo generates the motion between them, with native audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `end_image` | image URL, required | — | Last frame. JPEG, PNG, or WebP URL. |
| `duration` | 4 / 6 / 8 | 8 | Output length in seconds. |
| `resolution` | `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` | — | Output frame shape. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects; turning it off lowers the rate. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer 0–4294967295 | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds, Google's list price. With audio: $0.40 at 720p, $0.40 at 1080p, $0.60 at 4k. Without audio: $0.20 / $0.20 / $0.40 respectively.

| Output | 720p | 1080p | 4k |
|---|---|---|---|
| 4s with audio | $1.60 | $1.60 | $2.40 |
| 6s with audio | $2.40 | $2.40 | $3.60 |
| 8s with audio (default) | $3.20 | $3.20 | $4.80 |
| 8s without audio | $1.60 | $1.60 | $3.20 |

Failed runs are not charged.

### Prompting

- Keep both frames compatible in framing and lighting, or describe the transition explicitly.
- Describe how the subject travels from the first frame to the last.

### Limits

- Both frames are required.
- Use Veo 3.1 Fast for cheaper drafts.

### Also on SandBase

Other Veo 3.1 endpoints: [`google/veo3.1/text-to-video`](text-to-video.md), [`google/veo3.1/image-to-video`](image-to-video.md), [`google/veo3.1/reference-to-video`](reference-to-video.md), [`google/veo3.1/video-extend`](video-extend.md), [`google/veo3.1/fast/text-to-video`](fast/text-to-video.md), [`google/veo3.1/lite/text-to-video`](lite/text-to-video.md).

---
Machine-readable: [`catalog/models/google/veo3.1/first-last-frame-to-video.json`](../../../../catalog/models/google/veo3.1/first-last-frame-to-video.json) · Store page: https://www.sandbase.ai/model/google/veo3.1/first-last-frame-to-video
