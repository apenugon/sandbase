# LTX 2.5 Layout to Render API: pricing, parameters and code examples

`lightricks/ltx-2.5/layout-to-render` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lightricks.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lightricks%2Fltx-2.5%2Flayout-to-render#inspect)

**Price:** variable (reference: $1) · **Modes:** async

LTX 2.5 Layout to Render by Lightricks renders a rough 3D layout video, such as a clay render or viewport playblast, in the look of a reference image while keeping its camera motion and framing.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`, `usage.height`, `usage.width`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 19.25) * (Math.min((usage.width ?? 1920.0), (usage.height ?? 1080.0)) <= 720.0 ? 0.15 : (Math.min((usage.width ?? 1920.0), (usage.height ?? 1080.0)) <= 1080.0 ? 0.20 : 0.30))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.5%2Flayout-to-render#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.5%2Flayout-to-render#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.5/layout-to-render", "image": "https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/2d8d64f9-953e-40a0-9bb0-905286807895.png", "prompt": "Render the 3D scene in realistic cinematic lighting matching the reference look, with detailed materials and natural shadows.", "video": "https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/18809264-eab5-496f-bec7-38f855cb027f.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.5/layout-to-render', {'image': 'https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/2d8d64f9-953e-40a0-9bb0-905286807895.png', 'prompt': 'Render the 3D scene in realistic cinematic lighting matching the reference look, with detailed materials and natural shadows.', 'video': 'https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/18809264-eab5-496f-bec7-38f855cb027f.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lightricks/ltx-2.5/layout-to-render", {
  "image": "https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/2d8d64f9-953e-40a0-9bb0-905286807895.png",
  "prompt": "Render the 3D scene in realistic cinematic lighting matching the reference look, with detailed materials and natural shadows.",
  "video": "https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/18809264-eab5-496f-bec7-38f855cb027f.mp4"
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
	result, err := c.Run(ctx, "lightricks/ltx-2.5/layout-to-render", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/2d8d64f9-953e-40a0-9bb0-905286807895.png",
		"prompt": "Render the 3D scene in realistic cinematic lighting matching the reference look, with detailed materials and natural shadows.",
		"video": "https://static.sandbase.ai/examples/15060c03-efd0-4836-9212-d435638b39c0/input/18809264-eab5-496f-bec7-38f855cb027f.mp4",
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
| `image` | string | yes | Look reference guiding lighting, materials and visual style for the whole shot. Center-cropped and scaled to the video's dimensions; at most 15 MB as PNG.  |
| `video` | string | yes | URL of the 3D layout video, such as a clay render or viewport playblast. Constant 20–60 fps, up to 385 frames, long side at most 1920 pixels, short side at least 512 pixels. Camera motion and framing are kept.  |
| `prompt` | string | yes | Describe the intended render, including the action and any important visual details.  |

## Details

LTX 2.5 Layout to Render turns a rough 3D layout video, such as a clay render or viewport playblast, into a finished shot in the look of a reference image, keeping the original camera motion and framing.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | The intended render: action and key visual details. Up to 5,000 characters. |
| `video` | video URL, required | — | Layout video. Constant 20–60 fps, up to 385 frames, long side ≤ 1920 px, short side ≥ 512 px. |
| `image` | image URL, required | — | Look reference for lighting, materials and style. Center-cropped to the video's dimensions. |

The output has the same size and length as the layout video.

### Billing

You pay per second of output video; the rate depends on its shorter side. Fractional seconds are billed proportionally.

| Shorter side | Per second | 5 s video |
|---|---|---|
| up to 720 px | $0.15 | $0.75 |
| 721–1080 px | $0.20 | $1.00 |
| 1081–1920 px | $0.30 | $1.50 |

Failed runs are not charged.

### Also on SandBase

Related: [`lightricks/ltx-2.5/upscale`](upscale.md).

---
Machine-readable: [`catalog/models/lightricks/ltx-2.5/layout-to-render.json`](../../../../catalog/models/lightricks/ltx-2.5/layout-to-render.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.5/layout-to-render
