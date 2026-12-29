# PixVerse V5.5 Image to Video API: pricing, parameters and code examples

`pixverse/v5.5/image-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/pixverse.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fv5.5%2Fimage-to-video#inspect)

**Price:** $0.45–$2.74 per run in these examples (actual price may fall outside this range) · **Modes:** async

PixVerse V5.5 image-to-video animates a first-frame image into a 5, 8 or 10 second clip from a text prompt at 360p to 1080p, with style presets and optional generated audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio_switch`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, generate_audio_switch=false, resolution="360p" | 0.45 |
| duration=5, generate_audio_switch=false, resolution="540p" | 0.45 |
| duration=5, generate_audio_switch=false, resolution="720p" | 0.6 |
| duration=5, generate_audio_switch=false, resolution="1080p" | 1.2 |
| duration=5, generate_audio_switch=true, resolution="360p" | 0.55 |
| duration=5, generate_audio_switch=true, resolution="540p" | 0.55 |
| duration=5, generate_audio_switch=true, resolution="720p" | 0.7 |
| duration=5, generate_audio_switch=true, resolution="1080p" | 1.3 |
| duration=8, generate_audio_switch=false, resolution="360p" | 0.9 |
| duration=8, generate_audio_switch=false, resolution="540p" | 0.9 |
| duration=8, generate_audio_switch=false, resolution="720p" | 1.2 |
| duration=8, generate_audio_switch=false, resolution="1080p" | 2.4 |
| duration=8, generate_audio_switch=true, resolution="360p" | 1 |
| duration=8, generate_audio_switch=true, resolution="540p" | 1 |
| duration=8, generate_audio_switch=true, resolution="720p" | 1.3 |
| duration=8, generate_audio_switch=true, resolution="1080p" | 2.5 |
| duration=10, generate_audio_switch=false, resolution="360p" | 0.99 |
| duration=10, generate_audio_switch=false, resolution="540p" | 0.99 |
| duration=10, generate_audio_switch=false, resolution="720p" | 1.32 |
| duration=10, generate_audio_switch=false, resolution="1080p" | 2.64 |
| duration=10, generate_audio_switch=true, resolution="360p" | 1.09 |
| duration=10, generate_audio_switch=true, resolution="540p" | 1.09 |
| duration=10, generate_audio_switch=true, resolution="720p" | 1.42 |
| duration=10, generate_audio_switch=true, resolution="1080p" | 2.74 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 1.20 : (params.resolution ?? "720p") == "720p" ? 0.60 : 0.45) * ((params.duration ?? 5) == 10 ? 2.2 : (params.duration ?? 5) == 8 ? 2.0 : 1.0) + ((params.generate_audio_switch ?? false) ? 0.10 : 0.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv5.5%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv5.5%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v5.5/image-to-video", "image": "https://static.sandbase.ai/examples/d1d82462-8ca3-4cd0-b41b-05ac1d8ca21e/input/bdd96c51-d61b-401a-af5b-12e5ed5fef83.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v5.5/image-to-video', {'image': 'https://static.sandbase.ai/examples/d1d82462-8ca3-4cd0-b41b-05ac1d8ca21e/input/bdd96c51-d61b-401a-af5b-12e5ed5fef83.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/v5.5/image-to-video", {
  "image": "https://static.sandbase.ai/examples/d1d82462-8ca3-4cd0-b41b-05ac1d8ca21e/input/bdd96c51-d61b-401a-af5b-12e5ed5fef83.png",
  "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"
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
	result, err := c.Run(ctx, "pixverse/v5.5/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/d1d82462-8ca3-4cd0-b41b-05ac1d8ca21e/input/bdd96c51-d61b-401a-af5b-12e5ed5fef83.png",
		"prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot",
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
| `seed` | integer |  | The same seed and the same prompt given to the same version of the model will output the same video every time.  |
| `image` | string | yes | URL of the image to use as the first frame  |
| `style` | string |  | The style of the generated video one of: `anime`, `3d_animation`, `clay`, `comic`, `cyberpunk` |
| `prompt` | string | yes | Prompt  |
| `duration` | integer |  | The duration of the generated video in seconds. Longer durations cost more. 1080p videos are limited to 5 or 8 seconds one of: `5`, `8`, `10`; default `5` |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue) default `false` |

## Details

PixVerse V5.5 image-to-video animates a first-frame image into a 5, 8 or 10 second clip from a text prompt at 360p to 1080p, with style presets and optional generated audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` / `10` | 5 | Output length in seconds. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration, plus an add-on when audio is on:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.45 | $0.45 | $0.60 | $1.20 |
| 8s | $0.90 | $0.90 | $1.20 | $2.40 |
| 10s | $0.99 | $0.99 | $1.32 | — |
| 5s with audio | $0.55 | $0.55 | $0.70 | $1.30 |
1080p supports up to 8 seconds.
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: [`pixverse/v5.5/effects`](effects.md), [`pixverse/v5.5/text-to-video`](text-to-video.md), [`pixverse/v5.5/transition`](transition.md), [`pixverse/v6/image-to-video`](../v6/image-to-video.md), [`pixverse/v6/text-to-video`](../v6/text-to-video.md).

---
Machine-readable: [`catalog/models/pixverse/v5.5/image-to-video.json`](../../../../catalog/models/pixverse/v5.5/image-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v5.5/image-to-video
