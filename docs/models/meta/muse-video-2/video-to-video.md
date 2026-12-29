# Meta Muse Video 2 Video to Video API: pricing, parameters and code examples

`meta/muse-video-2/video-to-video` · video generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meta.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-video-2%2Fvideo-to-video#inspect)

**Price:** variable (reference: $2.8) · **Modes:** async

Edit or restyle up to 5 input videos with a text prompt, adding, removing, or replacing objects and characters or changing the camera, using Meta Muse Video 2.

## Pricing

- Depends on parameters (`params.duration`, `params.videos`).

Formula: `(Math.min((media_duration(params.videos) ?? 30.0), 30.0) + (params.duration ?? 5)) * 0.08`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fmuse-video-2%2Fvideo-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fmuse-video-2%2Fvideo-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/muse-video-2/video-to-video", "aspect_ratio": "16:9", "prompt": "Turn @Video1 into a snowy winter night, keeping the camera move.", "videos": ["https://static.sandbase.ai/examples/648a686b-c04f-4216-aa23-7486ad57988f/input/a581d1f5-f774-4aed-bf58-a4fae1ffbdaf.mp4"]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/muse-video-2/video-to-video', {'aspect_ratio': '16:9', 'prompt': 'Turn @Video1 into a snowy winter night, keeping the camera move.', 'videos': ['https://static.sandbase.ai/examples/648a686b-c04f-4216-aa23-7486ad57988f/input/a581d1f5-f774-4aed-bf58-a4fae1ffbdaf.mp4']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meta/muse-video-2/video-to-video", {
  "aspect_ratio": "16:9",
  "prompt": "Turn @Video1 into a snowy winter night, keeping the camera move.",
  "videos": [
    "https://static.sandbase.ai/examples/648a686b-c04f-4216-aa23-7486ad57988f/input/a581d1f5-f774-4aed-bf58-a4fae1ffbdaf.mp4"
  ]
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
	result, err := c.Run(ctx, "meta/muse-video-2/video-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"prompt": "Turn @Video1 into a snowy winter night, keeping the camera move.",
		"videos": []any{"https://static.sandbase.ai/examples/648a686b-c04f-4216-aa23-7486ad57988f/input/a581d1f5-f774-4aed-bf58-a4fae1ffbdaf.mp4"},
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
| `audios` | array |  | Up to 5 voice or music clips, referred to as @Audio1, @Audio2, ... in the prompt. Only the first 30 seconds of each clip are used.  |
| `images` | array |  | Up to 20 reference images (characters, products, places, first frames), referred to as @Image1, @Image2, ... in the prompt.  |
| `prompt` | string | yes | What to change in @Video1: restyle it, add, remove or replace an object or character, add effects, or change the camera or motion. Refer to inputs as @Video1, @Image1, @Audio1, ...  |
| `videos` | array | yes | Up to 5 videos to edit or reference, referred to as @Video1, @Video2, ... Each must be at least 4 seconds and all together at most 30 seconds.  |
| `duration` | integer |  | Length of the generated video in seconds (4-30). default `5`; range 4–30 |
| `resolution` | string |  | Resolution of the generated video. one of: `720p`; default `"720p"` |
| `aspect_ratio` | string |  | Aspect ratio of the generated video. Omit to use the supported ratio closest to the input. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` |

## Details

Meta Muse Video 2 edits input videos with a text prompt: restyle, add, remove, or replace objects and characters, add effects, or change the camera and motion.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | What to change in @Video1. Refer to inputs as @Video1, @Image1, @Audio1, … |
| `videos` | video URL[] (1–5), required | — | Each at least 4 seconds, at most 30 seconds in total. |
| `images` | image URL[] (≤20) | — | Reference images, @Image1, @Image2, … |
| `audios` | audio URL[] (≤5) | — | Voice or music clips, @Audio1, … |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | — | Omit to use the ratio closest to the first video. |
| `duration` | integer 4–30 | 5 | Output length in seconds. |
| `resolution` | `720p` | `720p` | Only 720p is available. |
### Billing
$0.08 per second of input video processed (all `videos` combined) plus $0.08 per second of generated video.
| Input + output | Price |
|---|---:|
| 5s + 5s | $0.80 |
| 10s + 10s | $1.60 |
| 30s + 30s | $4.80 |
If the input duration cannot be read, it is billed as 30 seconds. Failed runs are not charged.
### Also on SandBase
Other Muse Video 2 endpoints: [`meta/muse-video-2/text-to-video`](text-to-video.md), [`meta/muse-video-2/image-to-video`](image-to-video.md), [`meta/muse-video-2/reference-to-video`](reference-to-video.md), [`meta/muse-video-2/continue-video`](continue-video.md).

---
Machine-readable: [`catalog/models/meta/muse-video-2/video-to-video.json`](../../../../catalog/models/meta/muse-video-2/video-to-video.json) · Store page: https://www.sandbase.ai/model/meta/muse-video-2/video-to-video
