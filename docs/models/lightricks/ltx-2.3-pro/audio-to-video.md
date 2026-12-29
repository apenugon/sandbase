# LTX 2.3 Pro Audio to Video API: pricing, parameters and code examples

`lightricks/ltx-2.3-pro/audio-to-video` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lightricks.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lightricks%2Fltx-2.3-pro%2Faudio-to-video#inspect)

**Price:** variable (reference: $0.5) · **Modes:** async

Ltx 2.3 Pro Audio To Video by Lightricks - advanced AI model for audio-to-video. Delivers high-quality results with fast inference, suitable for both creative and production workflows.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 5.0) * 0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.3-pro%2Faudio-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.3-pro%2Faudio-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.3-pro/audio-to-video", "audio": "https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/033e9797-2daf-4d8b-aae3-74eee1a9b8d6.mp3", "image": "https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/c790a0f6-daad-468d-ad20-666837bc95ba.png", "prompt": "A woman whispering to the microphone"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.3-pro/audio-to-video', {'audio': 'https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/033e9797-2daf-4d8b-aae3-74eee1a9b8d6.mp3', 'image': 'https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/c790a0f6-daad-468d-ad20-666837bc95ba.png', 'prompt': 'A woman whispering to the microphone'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lightricks/ltx-2.3-pro/audio-to-video", {
  "audio": "https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/033e9797-2daf-4d8b-aae3-74eee1a9b8d6.mp3",
  "image": "https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/c790a0f6-daad-468d-ad20-666837bc95ba.png",
  "prompt": "A woman whispering to the microphone"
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
	result, err := c.Run(ctx, "lightricks/ltx-2.3-pro/audio-to-video", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/033e9797-2daf-4d8b-aae3-74eee1a9b8d6.mp3",
		"image": "https://static.sandbase.ai/examples/d329ed93-dcc3-4816-a380-9ef3c56b9ed8/input/c790a0f6-daad-468d-ad20-666837bc95ba.png",
		"prompt": "A woman whispering to the microphone",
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
| `audio` | string | yes | URL of the audio file to generate a video from. Duration must be between 2 and 20 seconds. Must be publicly accessible or base64 data URI.  |
| `image` | string | yes | URL of an image to use as the first frame of the video. If not provided, prompt is required.  |
| `prompt` | string | yes | Text description of how the video should be generated. Required if image_url is not provided. When image_url is provided, this describes how the image should be animated.  |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input media. one of: `16:9`, `9:16` |

## Details

LTX 2.3 Pro audio-to-video: animate an image into a video that follows an audio track, such as a voice or song.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `image` | image URL, required | — | Image to animate. JPEG, PNG, or WebP URL. |
| `audio` | audio URL, required | — | Audio that drives the video. |
| `aspect_ratio` | `16:9` / `9:16` | — | Output frame shape. |

### Billing

$0.10 per output second; the output is as long as the audio. The quote before submission assumes 5 seconds.

| Audio | Price |
|---|---|
| 5s audio | $0.50 |
| 10s audio | $1.00 |
| 20s audio | $2.00 |

Failed runs are not charged.

### Prompting

- Describe the scene and motion; timing follows the audio.

### Also on SandBase

Other LTX 2.3 endpoints: [`lightricks/ltx-2.3-pro/text-to-video`](text-to-video.md), [`lightricks/ltx-2.3-pro/image-to-video`](image-to-video.md), [`lightricks/ltx-2.3-pro/retake`](retake.md), [`lightricks/ltx-2.3-pro/video-extend`](video-extend.md).

---
Machine-readable: [`catalog/models/lightricks/ltx-2.3-pro/audio-to-video.json`](../../../../catalog/models/lightricks/ltx-2.3-pro/audio-to-video.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.3-pro/audio-to-video
