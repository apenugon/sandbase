# Happy Horse Video Edit API: pricing, parameters and code examples

`alibaba/happy-horse/video-edit` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappy-horse%2Fvideo-edit#inspect)

**Price:** variable (reference: $1.4) · **Modes:** async

Happy Horse Video Edit by Alibaba changes the look, objects, or scene of a 3 to 60 second clip from a text instruction and up to 5 reference images, keeping its motion and length, at 720p or 1080p.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * 2.0 * ((params.resolution ?? "720p") == "720p" ? 0.14 : 0.24)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappy-horse%2Fvideo-edit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappy-horse%2Fvideo-edit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happy-horse/video-edit", "prompt": "Make the scene snowy", "resolution": "720p", "video": "https://static.sandbase.ai/examples/d40d74d4-3ccc-4e10-8d82-cb6d7040edc4/input/19f9589e-def6-4f7b-a519-2d17f8de3364.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happy-horse/video-edit', {'prompt': 'Make the scene snowy', 'resolution': '720p', 'video': 'https://static.sandbase.ai/examples/d40d74d4-3ccc-4e10-8d82-cb6d7040edc4/input/19f9589e-def6-4f7b-a519-2d17f8de3364.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happy-horse/video-edit", {
  "prompt": "Make the scene snowy",
  "resolution": "720p",
  "video": "https://static.sandbase.ai/examples/d40d74d4-3ccc-4e10-8d82-cb6d7040edc4/input/19f9589e-def6-4f7b-a519-2d17f8de3364.mp4"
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
	result, err := c.Run(ctx, "alibaba/happy-horse/video-edit", sandbase.Params{
		"prompt": "Make the scene snowy",
		"resolution": "720p",
		"video": "https://static.sandbase.ai/examples/d40d74d4-3ccc-4e10-8d82-cb6d7040edc4/input/19f9589e-def6-4f7b-a519-2d17f8de3364.mp4",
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
| `seed` | integer |  | Random seed for reproducibility (0-2147483647).  |
| `video` | string | yes | URL of the source video to edit. Formats: MP4, MOV (H.264 recommended). Duration: 3-60 s. Longer side ≤ 2160 px, shorter side ≥ 320 px. Aspect ratio between 1:2.5 and 2.5:1. Frame rate > 8 fps. Max 100 MB. The output…  |
| `prompt` | string | yes | Text prompt describing the desired edit. Reference any supplied reference images using @Image1, @Image2, ... up to @Image5. Max 2500 characters.  |
| `resolution` | string |  | Output video resolution tier. one of: `720p`, `1080p`; default `"720p"` |
| `audio_setting` | string |  | Audio handling. 'auto': model decides whether to regenerate audio. 'origin': preserve the original audio from the input video. one of: `auto`, `origin`; default `"auto"` |
| `reference_image_urls` | array |  | Optional reference images used to guide the edit (up to 5). Formats: JPEG, JPG, PNG, WEBP. Dimensions must be at least 300px. Aspect ratio between 1:2.5 and 2.5:1. Max 10 MB each.  |

## Details

Edit an existing clip with Happy Horse: restyle it, change objects or wardrobe, or rework the scene with an instruction. Optional reference images show the target look; the source motion and length are kept.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `video` | video URL, required | — | Source clip, Video 1 in the prompt. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `reference_image_urls` | image URL[] | — | Optional reference images for the new look. |
| `audio_setting` | `auto` / `origin` | `auto` | `auto` regenerates audio to match the edit; `origin` keeps the source track. |

### Billing

Alibaba bills the source and the edited output, which are the same length, so each source second bills twice: $0.28 at 720p and $0.48 at 1080p. The quote before submission assumes a 5-second source; the final charge uses the measured length.

| Source clip | 720p | 1080p |
|---|---|---|
| 3s | $0.84 | $1.44 |
| 5s | $1.40 | $2.40 |
| 10s | $2.80 | $4.80 |
| 15s | $4.20 | $7.20 |

Failed runs are not charged.

### Prompting

- Lead with the change and say what must stay: “make it a watercolor animation; keep her face and the camera move”.
- Draft at 720p; edits bill twice the source length.

### Limits

- Output length and framing follow the source video.

### Also on SandBase

Other Happy Horse endpoints: [`alibaba/happy-horse/text-to-video`](text-to-video.md), [`alibaba/happy-horse/image-to-video`](image-to-video.md), [`alibaba/happy-horse/reference-to-video`](reference-to-video.md), [`alibaba/wan/2.7/video-edit`](../wan/2.7/video-edit.md) (Wan alternative, bills output only).

---
Machine-readable: [`catalog/models/alibaba/happy-horse/video-edit.json`](../../../../catalog/models/alibaba/happy-horse/video-edit.json) · Store page: https://www.sandbase.ai/model/alibaba/happy-horse/video-edit
