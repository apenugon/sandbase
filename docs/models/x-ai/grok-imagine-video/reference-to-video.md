# Grok Imagine Video Reference to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/reference-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/xai.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=x-ai%2Fgrok-imagine-video%2Freference-to-video#inspect)

**Price:** about $0.562 per call · **Modes:** async

Grok Imagine Video is xAI's image-to-video AI model. Bring static images to life with fluid animation, consistent character motion, and professional-grade video output.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.562**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/reference-to-video", "aspect_ratio": "16:9", "duration": 6, "prompt": "The husky from @Image1 pulls the wooden sled from @Image2 through a snowy pine forest, snow spraying, cinematic tracking shot", "reference_image_urls": ["https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/9e0ba239-1baa-47c5-8f4f-31ef8fafb2ab.jpg", "https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/dcae090a-3399-4221-9d8d-2b9936801cb6.jpg"], "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/reference-to-video', {'aspect_ratio': '16:9', 'duration': 6, 'prompt': 'The husky from @Image1 pulls the wooden sled from @Image2 through a snowy pine forest, snow spraying, cinematic tracking shot', 'reference_image_urls': ['https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/9e0ba239-1baa-47c5-8f4f-31ef8fafb2ab.jpg', 'https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/dcae090a-3399-4221-9d8d-2b9936801cb6.jpg'], 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("x-ai/grok-imagine-video/reference-to-video", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "prompt": "The husky from @Image1 pulls the wooden sled from @Image2 through a snowy pine forest, snow spraying, cinematic tracking shot",
  "reference_image_urls": [
    "https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/9e0ba239-1baa-47c5-8f4f-31ef8fafb2ab.jpg",
    "https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/dcae090a-3399-4221-9d8d-2b9936801cb6.jpg"
  ],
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
	result, err := c.Run(ctx, "x-ai/grok-imagine-video/reference-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 6,
		"prompt": "The husky from @Image1 pulls the wooden sled from @Image2 through a snowy pine forest, snow spraying, cinematic tracking shot",
		"reference_image_urls": []any{"https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/9e0ba239-1baa-47c5-8f4f-31ef8fafb2ab.jpg", "https://static.sandbase.ai/examples/d5ed4b16-60d2-4ec4-bd49-5437be12848e/input/dcae090a-3399-4221-9d8d-2b9936801cb6.jpg"},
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
| `prompt` | string | yes | Text prompt describing the video to generate. Use @Image1, @Image2, etc. to reference specific images from reference_image_urls in order.  |
| `duration` | integer |  | Video duration in seconds. default `8`; range 1–10 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `4:3`, `3:2`, `1:1`, `2:3`, `3:4`, `9:16`; default `"16:9"` |
| `reference_image_urls` | array | yes | One or more reference image URLs to guide the video generation as style and content references. Reference in prompt as @Image1, @Image2, etc. Maximum 7 images.  |

## Details

Grok Imagine Video reference-to-video: up to 7 reference images keep characters and objects consistent in a 1–10 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `aspect_ratio` | `16:9` / `4:3` / `3:2` / `1:1` / `2:3` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–10 | 8 | Output length in seconds. |
| `reference_image_urls` | image URL[] (≤7), required | — | Reference images, up to 7. |

### Billing

On the SandBase API (`/v1/run`) you pay 65% of the prices below (35% off xAI's price). $0.07 per output second at 720p and $0.05 at 480p, plus $0.002 per reference image.

| Output, 1 reference image | 480p | 720p |
|---|---|---|
| 6s | $0.302 | $0.422 |
| 8s (default) | $0.402 | $0.562 |
| 10s | $0.502 | $0.702 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video](/models/x-ai/grok-imagine-video) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/reference-to-video.json`](../../../../catalog/models/x-ai/grok-imagine-video/reference-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/reference-to-video
