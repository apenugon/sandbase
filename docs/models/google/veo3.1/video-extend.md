# Veo 3.1 Video Extend API: pricing, parameters and code examples

`google/veo3.1/video-extend` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/google.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fveo3.1%2Fvideo-extend#inspect)

**Price:** $1.4–$2.8 per run in these examples (actual price may fall outside this range) · **Modes:** async

Veo 3.1 Video Extend by Google adds 7 seconds to an existing 720p clip from a text prompt on the full Veo 3.1 model, keeping subject, motion, and audio consistent; repeat calls extend it further.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=7, generate_audio=false, resolution="720p" | 1.4 |
| duration=7, generate_audio=true, resolution="720p" | 2.8 |

Formula: `(params.duration ?? 7) * ((params.resolution ?? "720p") == "720p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "1080p" ? ((params.generate_audio ?? true) ? 0.40 : 0.20) : (params.resolution ?? "720p") == "4k" ? ((params.generate_audio ?? true) ? 0.60 : 0.40) : (0 / 0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Fvideo-extend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fveo3.1%2Fvideo-extend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/veo3.1/video-extend", "aspect_ratio": "16:9", "duration": 7, "generate_audio": true, "prompt": "The raft spins out of the rapid into calm green water; the crew cheer, high-five with paddles and one of them flicks water at the camera", "resolution": "720p", "video": "https://static.sandbase.ai/examples/6f8f17ef-c448-4445-867e-80838306487a/input/bcd92412-a780-41d2-920a-5bac2b09b417.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/veo3.1/video-extend', {'aspect_ratio': '16:9', 'duration': 7, 'generate_audio': True, 'prompt': 'The raft spins out of the rapid into calm green water; the crew cheer, high-five with paddles and one of them flicks water at the camera', 'resolution': '720p', 'video': 'https://static.sandbase.ai/examples/6f8f17ef-c448-4445-867e-80838306487a/input/bcd92412-a780-41d2-920a-5bac2b09b417.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/veo3.1/video-extend", {
  "aspect_ratio": "16:9",
  "duration": 7,
  "generate_audio": true,
  "prompt": "The raft spins out of the rapid into calm green water; the crew cheer, high-five with paddles and one of them flicks water at the camera",
  "resolution": "720p",
  "video": "https://static.sandbase.ai/examples/6f8f17ef-c448-4445-867e-80838306487a/input/bcd92412-a780-41d2-920a-5bac2b09b417.mp4"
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
	result, err := c.Run(ctx, "google/veo3.1/video-extend", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 7,
		"generate_audio": true,
		"prompt": "The raft spins out of the rapid into calm green water; the crew cheer, high-five with paddles and one of them flicks water at the camera",
		"resolution": "720p",
		"video": "https://static.sandbase.ai/examples/6f8f17ef-c448-4445-867e-80838306487a/input/bcd92412-a780-41d2-920a-5bac2b09b417.mp4",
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
| `video` | string | yes | Video to extend: MP4 at 24 fps, 720p (for example a Veo output). Veo appends the requested duration to it.  |
| `prompt` | string | yes | The text prompt describing how the video should be extended  |
| `duration` | integer |  | Length of the generated extension in seconds. one of: `7`; default `7` |
| `resolution` | string |  | Output resolution. Extensions are generated at 720p. one of: `720p`; default `"720p"` |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input video. one of: `16:9`, `9:16` |
| `generate_audio` | boolean |  | Generate synchronized audio. Videos without audio are cheaper. default `true` |
| `negative_prompt` | string |  | What to avoid in the video.  |

## Details

Veo 3.1 video extend: continue an existing Veo clip by 7 seconds, keeping its subject, motion, and audio consistent.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `video` | video URL, required | — | Clip to continue (a Veo-generated video works best). |
| `duration` | 7 | 7 | Output length in seconds. |
| `resolution` | `720p` | `720p` | Sets the per-second rate. |
| `aspect_ratio` | `16:9` / `9:16` | — | Output frame shape. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects; turning it off lowers the rate. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer 0–4294967295 | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds, Google's list price. With audio: $0.40 at 720p. Without audio: $0.20 respectively.

| Output | 720p |
|---|---|
| 7s with audio (default) | $2.80 |
| 7s without audio | $1.40 |

Failed runs are not charged.

### Prompting

- Describe what happens next, not what is already in the clip.

### Limits

- Each call adds 7 seconds at 720p; call again on the result to keep extending.
- Use Veo 3.1 Fast for cheaper drafts.

### Also on SandBase

Other Veo 3.1 endpoints: [`google/veo3.1/text-to-video`](text-to-video.md), [`google/veo3.1/image-to-video`](image-to-video.md), [`google/veo3.1/first-last-frame-to-video`](first-last-frame-to-video.md), [`google/veo3.1/reference-to-video`](reference-to-video.md), [`google/veo3.1/fast/text-to-video`](fast/text-to-video.md), [`google/veo3.1/lite/text-to-video`](lite/text-to-video.md).

---
Machine-readable: [`catalog/models/google/veo3.1/video-extend.json`](../../../../catalog/models/google/veo3.1/video-extend.json) · Store page: https://www.sandbase.ai/model/google/veo3.1/video-extend
