# HappyWan Video Edit API: pricing, parameters and code examples

`alibaba/happywan/video-edit` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappywan%2Fvideo-edit#inspect)

**Price:** variable (reference: $1) · **Modes:** async

Wan 3.0 Video Edit restyles or modifies an input video from a text instruction, optionally guided by reference images and audio, keeping the original length.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `Math.round(usage.duration ?? media_duration(params.video) ?? 5.0) * (((params.resolution ?? "720p") == "1080p" ? 0.2 : (params.resolution ?? "720p") == "480p" ? 0.05 : 0.1) + ((params.resolution ?? "720p") == "1080p" ? 0.2 : (params.resolution ?? "720p") == "480p" ? 0.05 : 0.1))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Fvideo-edit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappywan%2Fvideo-edit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happywan/video-edit", "prompt": "Turn Video 1 into a hand-painted watercolour animation with soft paper texture and visible brush strokes, keep the motion and people the same", "video": "https://static.sandbase.ai/examples/945db8cb-f5bf-4128-bc8f-1cd927784c1a/input/0057f048-c158-4987-a802-1cf9ba449cc8.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happywan/video-edit', {'prompt': 'Turn Video 1 into a hand-painted watercolour animation with soft paper texture and visible brush strokes, keep the motion and people the same', 'video': 'https://static.sandbase.ai/examples/945db8cb-f5bf-4128-bc8f-1cd927784c1a/input/0057f048-c158-4987-a802-1cf9ba449cc8.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happywan/video-edit", {
  "prompt": "Turn Video 1 into a hand-painted watercolour animation with soft paper texture and visible brush strokes, keep the motion and people the same",
  "video": "https://static.sandbase.ai/examples/945db8cb-f5bf-4128-bc8f-1cd927784c1a/input/0057f048-c158-4987-a802-1cf9ba449cc8.mp4"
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
	result, err := c.Run(ctx, "alibaba/happywan/video-edit", sandbase.Params{
		"prompt": "Turn Video 1 into a hand-painted watercolour animation with soft paper texture and visible brush strokes, keep the motion and people the same",
		"video": "https://static.sandbase.ai/examples/945db8cb-f5bf-4128-bc8f-1cd927784c1a/input/0057f048-c158-4987-a802-1cf9ba449cc8.mp4",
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
| `video` | string | yes | URL of the input video (MP4 or MOV; 2-45 seconds, 24-60 fps, 240-4096px per side, under 200MB).  |
| `audios` | array |  | Up to 10 optional reference audio URLs or Base64 data URIs (WAV or MP3; 2-45s each, 45s total, under 15MB each).  |
| `images` | array |  | Up to 50 optional reference image URLs or Base64 data URIs (JPEG, PNG, BMP, WebP, HEIC, HEIF, TIFF, or GIF; up to 30MB each). Refer to them in the prompt as Image 1, Image 2, and so on.  |
| `prompt` | string | yes | Text instruction describing the editing. Refer to the input video as Video 1 and to reference images or audio as Image 1, Audio 1, and so on.  |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `generate_audio` | boolean |  | Generate a synchronized audio track. Pricing is the same either way. default `true` |

## Details

Change an existing clip with a sentence: restyle it, swap a subject or prop, or rework the setting. Optional reference images and audio guide the change. The result keeps the length and framing of the source.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 25,000 characters; longer prompts are truncated. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. MP4/MOV, 2–45s, 24–60fps, 240–4096px per side, ≤200MB. |
| `images` | image URL[] (≤50) | — | Referenced as Image 1, Image 2, … |
| `audios` | audio URL[] (≤10) | — | WAV/MP3, 2–45s each, 45s total, ≤15MB. Referenced as Audio 1, … |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `generate_audio` | boolean | true | Native dialogue, music, and effects. Same price on or off. |

There is no `duration` field; the output is as long as the source.

### Billing

Billing counts the source clip as input and the edited output, which has the same length. Each source second bills $0.10 at 480p, $0.20 at 720p, $0.40 at 1080p. References are not metered.

| Source clip | 480p | 720p | 1080p |
|---|---|---|---|
| 2s | $0.20 | $0.40 | $0.80 |
| 5s | $0.50 | $1.00 | $2.00 |
| 10s | $1.00 | $2.00 | $4.00 |
| 15s | $1.50 | $3.00 | $6.00 |

The quote shown before submission assumes a 5-second source ($1.00 at 720p); the final charge uses the measured length. Failed runs are not charged. Output files are copied to SandBase storage and the returned URL stays valid for 7 days; download anything you need to keep.

### Prompting

- Lead with the change and state what must stay: “turn the scene into clay animation; keep her face and the camera motion”.
- Refer to the source as Video 1 and to references as Image 1 or Audio 1.
- Draft at 480p; edits cost twice the source length.

### Limits

- The output aspect ratio follows the source video.
- To add new footage after the clip, use video-extend.

### Also on SandBase

Other HappyWan endpoints: [`alibaba/happywan/video`](video.md) (all modes in one schema), [`alibaba/happywan/text-to-video`](text-to-video.md), [`alibaba/happywan/image-to-video`](image-to-video.md), [`alibaba/happywan/reference-to-video`](reference-to-video.md), [`alibaba/happywan/video-extend`](video-extend.md).

---
Machine-readable: [`catalog/models/alibaba/happywan/video-edit.json`](../../../../catalog/models/alibaba/happywan/video-edit.json) · Store page: https://www.sandbase.ai/model/alibaba/happywan/video-edit
