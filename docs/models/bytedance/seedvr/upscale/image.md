# SeedVR2 Image Upscale API: pricing, parameters and code examples

`bytedance/seedvr/upscale/image` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/bytedance.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedvr%2Fupscale%2Fimage#inspect)

**Price:** $0.01 per call · **Modes:** async

Seedvr Upscale Image by Bytedance - AI-powered image editing, style transfer, and transformation. Edit photos with natural language instructions, remove backgrounds, change styles, and enhance images effortlessly.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedvr%2Fupscale%2Fimage#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedvr%2Fupscale%2Fimage#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedvr/upscale/image", "image": "https://static.sandbase.ai/examples/e9063ae5-ae76-45df-ba78-5b81c56d1157/input/99a0d455-36a3-421d-a064-48062fa13691.jpg", "target_resolution": "4k"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedvr/upscale/image', {'image': 'https://static.sandbase.ai/examples/e9063ae5-ae76-45df-ba78-5b81c56d1157/input/99a0d455-36a3-421d-a064-48062fa13691.jpg', 'target_resolution': '4k'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bytedance/seedvr/upscale/image", {
  "image": "https://static.sandbase.ai/examples/e9063ae5-ae76-45df-ba78-5b81c56d1157/input/99a0d455-36a3-421d-a064-48062fa13691.jpg",
  "target_resolution": "4k"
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
	result, err := c.Run(ctx, "bytedance/seedvr/upscale/image", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/e9063ae5-ae76-45df-ba78-5b81c56d1157/input/99a0d455-36a3-421d-a064-48062fa13691.jpg",
		"target_resolution": "4k",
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
| `image` | string | yes | The input image to be processed  |
| `output_format` | string |  | The format of the output image. one of: `png`, `jpg`; default `"jpg"` |
| `target_resolution` | string |  | The target resolution to upscale to. one of: `2k`, `4k`; default `"4k"` |

## Details

SeedVR2 restores and upscales a single image to 2K or 4K, sharpening detail without changing content.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Image to upscale. JPEG, PNG, or WebP URL. |
| `target_resolution` | `2k` / `4k` | `4k` | Output long-side tier. |
| `output_format` | `png` / `jpg` | `jpg` | Output file format. |

### Billing

$0.01 per image.

| Request | Price |
|---|---|
| One image | $0.01 |

Failed runs are not charged.

### Limits

- One image per request.

### Also on SandBase

Related: [`bytedance/seedvr/upscale/video`](video.md), [`topaz/upscale/image`](../../../topaz/upscale/image.md) (Topaz).

---
Machine-readable: [`catalog/models/bytedance/seedvr/upscale/image.json`](../../../../../catalog/models/bytedance/seedvr/upscale/image.json) · Store page: https://www.sandbase.ai/model/bytedance/seedvr/upscale/image
