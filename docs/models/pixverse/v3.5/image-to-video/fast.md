# PixVerse V3.5 Image to Video Fast API: pricing, parameters and code examples

`pixverse/v3.5/image-to-video/fast` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/pixverse.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fv3.5%2Fimage-to-video%2Ffast#inspect)

**Price:** $0.3–$0.4 per run in these examples (actual price may fall outside this range) · **Modes:** async

PixVerse V3.5 image-to-video animates a first-frame image into a 5 second clip from a text prompt at 360p to 720p, with style presets. Fast tier: quicker turnaround at a higher price.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="360p" | 0.3 |
| resolution="540p" | 0.3 |
| resolution="720p" | 0.4 |

Formula: `(params.resolution ?? "720p") == "720p" ? 0.40 : 0.30`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv3.5%2Fimage-to-video%2Ffast#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fv3.5%2Fimage-to-video%2Ffast#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/v3.5/image-to-video/fast", "image": "https://static.sandbase.ai/examples/5c8a3580-e2d8-4ad4-b4db-dcf8b6ab475d/input/5e4a088a-7d4b-4f60-a78c-6b21a2466cd8.png", "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/v3.5/image-to-video/fast', {'image': 'https://static.sandbase.ai/examples/5c8a3580-e2d8-4ad4-b4db-dcf8b6ab475d/input/5e4a088a-7d4b-4f60-a78c-6b21a2466cd8.png', 'prompt': 'The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/v3.5/image-to-video/fast", {
  "image": "https://static.sandbase.ai/examples/5c8a3580-e2d8-4ad4-b4db-dcf8b6ab475d/input/5e4a088a-7d4b-4f60-a78c-6b21a2466cd8.png",
  "prompt": "The warrior strides forward through the snowstorm as the glacier wolf walks beside her, slow tracking shot"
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
	result, err := c.Run(ctx, "pixverse/v3.5/image-to-video/fast", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/5c8a3580-e2d8-4ad4-b4db-dcf8b6ab475d/input/5e4a088a-7d4b-4f60-a78c-6b21a2466cd8.png",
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
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`; default `"720p"` |

## Details

PixVerse V3.5 image-to-video animates a first-frame image into a 5 second clip from a text prompt at 360p to 720p, with style presets. Fast tier: quicker turnaround at a higher price.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `resolution` | `360p` / `540p` / `720p` | `720p` | Sets the price tier. |
| `style` | `anime` / `3d_animation` / `clay` / `comic` / `cyberpunk` | — | Optional style preset. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per 5-second clip; the price depends on resolution:
| Output | 360p | 540p | 720p |
|---|---|---|---|
| 5s (default) | $0.30 | $0.30 | $0.40 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: [`pixverse/v3.5/effects`](../effects.md), [`pixverse/v3.5/image-to-video`](../image-to-video.md), [`pixverse/v3.5/text-to-video`](../text-to-video.md), [`pixverse/v3.5/text-to-video/fast`](../text-to-video/fast.md), [`pixverse/v6/image-to-video`](../../v6/image-to-video.md).

---
Machine-readable: [`catalog/models/pixverse/v3.5/image-to-video/fast.json`](../../../../../catalog/models/pixverse/v3.5/image-to-video/fast.json) · Store page: https://www.sandbase.ai/model/pixverse/v3.5/image-to-video/fast
