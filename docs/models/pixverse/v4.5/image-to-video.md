# PixVerse V4.5 Image to Video API: pricing, parameters and code examples

`pixverse/v4.5/image-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/pixverse.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fv4.5%2Fimage-to-video#inspect)

**Price:** $0.25–$1.4 per run in these examples (actual price may fall outside this range) · **Modes:** async

PixVerse V4.5 image-to-video animates a first-frame image into a 5 or 8 second clip from a text prompt at 360p to 1080p, with style presets.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="360p" | 0.25 |
| duration=5, resolution="540p" | 0.25 |
| duration=5, resolution="720p" | 0.35 |
| duration=5, resolution="1080p" | 0.7 |
| duration=8, resolution="360p" | 0.5 |
| duration=8, resolution="540p" | 0.5 |
| duration=8, resolution="720p" | 0.7 |
| duration=8, resolution="1080p" | 1.4 |

Formula: `((params.resolution ?? "720p") == "1080p" ? 0.70 : (params.resolution ?? "720p") == "720p" ? 0.35 : 0.25) * ((params.duration ?? 5) == 8 ? 2.0 : 1.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv4.5%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv4.5%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v4.5/image-to-video", "image": "https://static.sandbase.ai/examples/0b4127c2-1bff-4f79-930b-1ae57dc117c4/input/4b0ace35-b798-4086-922a-23d96c1c5713.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v4.5/image-to-video', {'image': 'https://static.sandbase.ai/examples/0b4127c2-1bff-4f79-930b-1ae57dc117c4/input/4b0ace35-b798-4086-922a-23d96c1c5713.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/v4.5/image-to-video", {
  "image": "https://static.sandbase.ai/examples/0b4127c2-1bff-4f79-930b-1ae57dc117c4/input/4b0ace35-b798-4086-922a-23d96c1c5713.png",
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
	result, err := c.Run(ctx, "pixverse/v4.5/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/0b4127c2-1bff-4f79-930b-1ae57dc117c4/input/4b0ace35-b798-4086-922a-23d96c1c5713.png",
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
| `duration` | integer |  | The duration of the generated video in seconds. 8s videos cost double. 1080p videos are limited to 5 seconds one of: `5`, `8`; default `5` |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |

## Details

PixVerse V4.5 image-to-video animates a first-frame image into a 5 or 8 second clip from a text prompt at 360p to 1080p, with style presets.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `5` / `8` | 5 | Output length in seconds. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.25 | $0.25 | $0.35 | $0.70 |
| 8s | $0.50 | $0.50 | $0.70 | $1.40 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: [`pixverse/v4.5/effects`](effects.md), [`pixverse/v4.5/image-to-video/fast`](image-to-video/fast.md), [`pixverse/v4.5/text-to-video`](text-to-video.md), [`pixverse/v4.5/text-to-video/fast`](text-to-video/fast.md), [`pixverse/v6/image-to-video`](../v6/image-to-video.md).

---
Machine-readable: [`catalog/models/pixverse/v4.5/image-to-video.json`](../../../../catalog/models/pixverse/v4.5/image-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/v4.5/image-to-video
