# Grok Imagine Video 1.5 Image to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/1.5/image-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/xai.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=x-ai%2Fgrok-imagine-video%2F1.5%2Fimage-to-video#inspect)

**Price:** variable (reference: $0.85) · **Modes:** async

Grok Imagine Video 1.5 is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and professional-grade video output.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.85**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2F1.5%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2F1.5%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/1.5/image-to-video", "duration": 6, "image": "https://static.sandbase.ai/examples/0d6a1b6c-2b9b-4cfd-8103-75d27c3ca0ee/input/d5b28a8c-5a71-42b5-92f8-65e88a410fd6.jpg", "prompt": "The camera slowly rises and glides over the red boathouses toward the fjord, a small rowing boat leaves a gentle wake, gulls call", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/1.5/image-to-video', {'duration': 6, 'image': 'https://static.sandbase.ai/examples/0d6a1b6c-2b9b-4cfd-8103-75d27c3ca0ee/input/d5b28a8c-5a71-42b5-92f8-65e88a410fd6.jpg', 'prompt': 'The camera slowly rises and glides over the red boathouses toward the fjord, a small rowing boat leaves a gentle wake, gulls call', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("x-ai/grok-imagine-video/1.5/image-to-video", {
  "duration": 6,
  "image": "https://static.sandbase.ai/examples/0d6a1b6c-2b9b-4cfd-8103-75d27c3ca0ee/input/d5b28a8c-5a71-42b5-92f8-65e88a410fd6.jpg",
  "prompt": "The camera slowly rises and glides over the red boathouses toward the fjord, a small rowing boat leaves a gentle wake, gulls call",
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
	result, err := c.Run(ctx, "x-ai/grok-imagine-video/1.5/image-to-video", sandbase.Params{
		"duration": 6,
		"image": "https://static.sandbase.ai/examples/0d6a1b6c-2b9b-4cfd-8103-75d27c3ca0ee/input/d5b28a8c-5a71-42b5-92f8-65e88a410fd6.jpg",
		"prompt": "The camera slowly rises and glides over the red boathouses toward the fjord, a small rowing boat leaves a gentle wake, gulls call",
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
| `image` | string | yes | URL of the input image for video generation.  |
| `prompt` | string | yes | Text description of desired changes or motion in the video.  |
| `duration` | integer |  | Video duration in seconds. default `6`; range 1–15 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |

## Details

Grok Imagine Video 1.5 image-to-video: animate a picture into a 1–15 second clip with native audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 6 | Output length in seconds. |

### Billing

On the SandBase API (`/v1/run`) you pay 65% of the prices below (35% off xAI's price). Per output second: $0.08 at 480p and $0.14 at 720p, plus $0.01 per request for the input image.

| Output | 480p | 720p |
|---|---|---|
| 6s (default) | $0.49 | $0.85 |
| 10s | $0.81 | $1.41 |
| 15s | $1.21 | $2.11 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video 1.5](../../grok-imagine-video-1.5.md) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video-1.5`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/1.5/image-to-video.json`](../../../../../catalog/models/x-ai/grok-imagine-video/1.5/image-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/1.5/image-to-video
