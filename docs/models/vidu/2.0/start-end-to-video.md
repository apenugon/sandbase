# Vidu 2.0 Start-End to Video API: pricing, parameters and code examples

`vidu/2.0/start-end-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/vidu.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Fstart-end-to-video#inspect)

**Price:** $0.2 per run · **Modes:** async

Vidu 2.0 start-end-to-video generates a 4 second clip that moves from a start frame to an end frame, guided by a text prompt.

## Pricing

- **$0.2 per run** (USD)
- Formula: `0.20`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vidu%2F2.0%2Fstart-end-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vidu%2F2.0%2Fstart-end-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/start-end-to-video", "prompt": "Transform the car frame into a complete vehicle.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png", "end_image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/2.0/start-end-to-video', {'prompt': 'Transform the car frame into a complete vehicle.', 'image': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png', 'end_image': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vidu/2.0/start-end-to-video", {
  "prompt": "Transform the car frame into a complete vehicle.",
  "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png",
  "end_image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png"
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
	result, err := c.Run(ctx, "vidu/2.0/start-end-to-video", sandbase.Params{
		"prompt": "Transform the car frame into a complete vehicle.",
		"image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_image_0.png",
		"end_image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/start-end-to-video/input_end_image_1.png",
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
| `seed` | integer |  | Random seed for generation  |
| `image` | string | yes | URL of the image to use as the first frame  |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `end_image` | string | yes | URL of the image to use as the last frame  |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu 2.0 start-end-to-video generates a 4 second clip that moves from a start frame to an end frame, guided by a text prompt.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `end_image` | image URL, required | — | End frame image URL. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay a flat price per clip:
| Output | Price |
|---|---|
| 1 clip | $0.20 |
Failed runs are not charged.
### Prompting
- Use two frames with similar framing and describe how the scene changes between them.
### Also on SandBase
Related: [`vidu/2.0/image-to-video`](image-to-video.md), [`vidu/2.0/reference-to-image`](reference-to-image.md), [`vidu/2.0/reference-to-video`](reference-to-video.md), [`vidu/q4/image-to-video`](../q4/image-to-video.md), [`vidu/q3/text-to-video`](../q3/text-to-video.md).

---
Machine-readable: [`catalog/models/vidu/2.0/start-end-to-video.json`](../../../../catalog/models/vidu/2.0/start-end-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/2.0/start-end-to-video
