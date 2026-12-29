# Nano Banana 3 Upscale API: pricing, parameters and code examples

`google/nano-banana-3/upscale` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/google.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fnano-banana-3%2Fupscale#inspect)

**Price:** $0.0504–$0.3402 per run in these examples (actual price may fall outside this range) · **Modes:** async

Nano Banana 3 Upscale re-renders an image at 2K, 4K or 8K with Google's Nano Banana 3, keeping the composition, colors and text while adding sharpness and fine detail.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="2K" | 0.0504 |
| resolution="4K" | 0.113 |
| resolution="8K" | 0.3402 |

Formula: `((params.resolution ?? "2K") == "8K" ? 0.3402 : (params.resolution ?? "2K") == "4K" ? 0.113 : 0.0504)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-3%2Fupscale#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-3%2Fupscale#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-3/upscale", "image": "https://static.sandbase.ai/examples/482ea04d-91ab-4276-946b-93c2d3d70686/input/7010fa15-9e3f-490e-a7d9-adc9a80ca8f4.jpg", "prompt": "detailed painting of a butterfly resting on a flower"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3/upscale', {'image': 'https://static.sandbase.ai/examples/482ea04d-91ab-4276-946b-93c2d3d70686/input/7010fa15-9e3f-490e-a7d9-adc9a80ca8f4.jpg', 'prompt': 'detailed painting of a butterfly resting on a flower'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/nano-banana-3/upscale", {
  "image": "https://static.sandbase.ai/examples/482ea04d-91ab-4276-946b-93c2d3d70686/input/7010fa15-9e3f-490e-a7d9-adc9a80ca8f4.jpg",
  "prompt": "detailed painting of a butterfly resting on a flower"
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
	result, err := c.Run(ctx, "google/nano-banana-3/upscale", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/482ea04d-91ab-4276-946b-93c2d3d70686/input/7010fa15-9e3f-490e-a7d9-adc9a80ca8f4.jpg",
		"prompt": "detailed painting of a butterfly resting on a flower",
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
| `image` | string | yes | URL of the input image.  |
| `prompt` | string | yes | One short line describing what the image shows, for example "product photo of a white sneaker". It guides detail reconstruction; the upscaling instructions are added for you.  |
| `resolution` | string |  | Output resolution tier. Tiers are by pixel area; the output keeps the input aspect ratio. one of: `2K`, `4K`, `8K`; default `"2K"` |

## Details

Re-render an image at a higher resolution with Nano Banana 3. The composition, colors and text are kept; sharpness and fine detail are added.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Image to upscale. |
| `prompt` | string, required | — | One short line describing what the image shows, for example `product photo of a white sneaker`. Up to 500 characters. |
| `resolution` | `2K` / `4K` / `8K` | `2K` | Target tier by pixel area. The output keeps the input aspect ratio. |
### Billing
| Resolution | Price |
|---|---|
| 2K (default) | $0.0504 |
| 4K | $0.113 |
| 8K | $0.3402 |
Failed runs are not charged.
### Prompting
- `prompt` only describes the image; the upscaling instructions are added for you.
- Start from the cleanest source image you have.
### Limits
- This is generative upscaling: fine textures and small text can change. Check the result before final use.
- One image per request.
### Also on SandBase
- [`google/nano-banana-3/edit`](edit.md): edit or combine images with an instruction.
- `google/nano-banana-3/segment`, `google/nano-banana-3/dense-perception`.

---
Machine-readable: [`catalog/models/google/nano-banana-3/upscale.json`](../../../../catalog/models/google/nano-banana-3/upscale.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3/upscale
