# Grok Imagine Video 1.5 Reference to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/1.5/reference-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/xai.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=x-ai%2Fgrok-imagine-video%2F1.5%2Freference-to-video#inspect)

**Price:** variable (reference: $1.13) · **Modes:** async

Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and professional-grade video output.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$1.13**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2F1.5%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2F1.5%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/1.5/reference-to-video", "aspect_ratio": "16:9", "duration": 6, "images": ["https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/6a537e37-982b-49cb-b0a2-f1fae3e4f446.jpg", "https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/ff8bc600-bdf2-449a-b860-fc10e493c9a7.jpg"], "prompt": "The man from <IMAGE_0> climbs into the lamp room from <IMAGE_1>, lights the big lamp and watches the beam sweep across the dark sea, wind howling outside", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/1.5/reference-to-video', {'aspect_ratio': '16:9', 'duration': 6, 'images': ['https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/6a537e37-982b-49cb-b0a2-f1fae3e4f446.jpg', 'https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/ff8bc600-bdf2-449a-b860-fc10e493c9a7.jpg'], 'prompt': 'The man from <IMAGE_0> climbs into the lamp room from <IMAGE_1>, lights the big lamp and watches the beam sweep across the dark sea, wind howling outside', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("x-ai/grok-imagine-video/1.5/reference-to-video", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "images": [
    "https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/6a537e37-982b-49cb-b0a2-f1fae3e4f446.jpg",
    "https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/ff8bc600-bdf2-449a-b860-fc10e493c9a7.jpg"
  ],
  "prompt": "The man from <IMAGE_0> climbs into the lamp room from <IMAGE_1>, lights the big lamp and watches the beam sweep across the dark sea, wind howling outside",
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
	result, err := c.Run(ctx, "x-ai/grok-imagine-video/1.5/reference-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 6,
		"images": []any{"https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/6a537e37-982b-49cb-b0a2-f1fae3e4f446.jpg", "https://static.sandbase.ai/examples/0fd64d9e-cf30-48d5-906e-35af828031a6/input/ff8bc600-bdf2-449a-b860-fc10e493c9a7.jpg"},
		"prompt": "The man from <IMAGE_0> climbs into the lamp room from <IMAGE_1>, lights the big lamp and watches the beam sweep across the dark sea, wind howling outside",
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
| `images` | array | yes | One or more reference image URLs to guide the video generation as style and content references. Reference in prompt as <IMAGE_0>, <IMAGE_1>, etc. Maximum 7 images.  |
| `prompt` | string | yes | Text prompt describing the video. Tag references as <IMAGE_0>, <IMAGE_1>, etc.  |
| `duration` | integer |  | Video duration in seconds. default `8`; range 1–15 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |

## Details

Grok Imagine Video 1.5 reference-to-video: reference images keep characters and objects consistent in a 1–15 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output frame shape. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 8 | Output length in seconds. |
| `images` | image URL[], required | — | Reference images, Image 1, Image 2, … |

### Billing

On the SandBase API (`/v1/run`) you pay 65% of the prices below (35% off xAI's price). Per output second: $0.08 at 480p and $0.14 at 720p, plus $0.01 per reference image.

| Output | 480p | 720p |
|---|---|---|
| 8s (default) | $0.65 | $1.13 |
| 15s | $1.21 | $2.11 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video 1.5](../../grok-imagine-video-1.5.md) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video-1.5`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/1.5/reference-to-video.json`](../../../../../catalog/models/x-ai/grok-imagine-video/1.5/reference-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/1.5/reference-to-video
