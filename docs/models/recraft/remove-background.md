# Recraft Remove Background API: pricing, parameters and code examples

`recraft/remove-background` · image generation model · Recraft · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/recraft.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=recraft%2Fremove-background#inspect)

**Price:** $0.01 per run · **Modes:** async

Recraft Remove Background cuts the subject out of a raster or vector image and returns it on a transparent background. It accepts PNG, JPG, WebP and SVG input up to 16 MP, returns lossless WebP or PNG for raster images, and keeps SVG input as SVG.

## Pricing

- **$0.01 per run** (USD)
- Formula: `0.01`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=recraft%2Fremove-background#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=recraft%2Fremove-background#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recraft/remove-background", "image": "https://static.sandbase.ai/examples/ade996f0-f88f-4fcf-baa7-fb443d36f7a2/input/f8c5eb51-e0c9-4785-bdbe-5d5383f22313.png", "output_format": "png"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('recraft/remove-background', {'image': 'https://static.sandbase.ai/examples/ade996f0-f88f-4fcf-baa7-fb443d36f7a2/input/f8c5eb51-e0c9-4785-bdbe-5d5383f22313.png', 'output_format': 'png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("recraft/remove-background", {
  "image": "https://static.sandbase.ai/examples/ade996f0-f88f-4fcf-baa7-fb443d36f7a2/input/f8c5eb51-e0c9-4785-bdbe-5d5383f22313.png",
  "output_format": "png"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "recraft/remove-background", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/ade996f0-f88f-4fcf-baa7-fb443d36f7a2/input/f8c5eb51-e0c9-4785-bdbe-5d5383f22313.png",
		"output_format": "png",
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
| `image` | string | yes | Image to process, as a file or URL. PNG, JPG, WebP or SVG, under 20 MB and up to 16 MP, with sides between 256 and 4096 px.  |
| `output_format` | string |  | Raster output format. WebP is lossless. SVG input always returns SVG. one of: `webp`, `png`; default `"webp"` |

## Details

Cut the subject out of an image with Recraft and get it back on a transparent background. Raster images come back as lossless WebP or PNG; SVG input stays SVG.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image file or URL, required | — | PNG, JPG, WebP or SVG, under 20 MB and up to 16 MP, sides 256–4096 px. Smaller SVGs are scaled up. |
| `output_format` | `webp` / `png` | `webp` | Raster output format. WebP is lossless. Ignored for SVG input. |
### Billing
$0.01 per image. Failed runs are not charged.
### Limits
- One image per request.
- Sides must be between 256 and 4096 px.
### Also on SandBase
- [`recraft/recraft/v4.1`](recraft/v4.1.md): generate images with Recraft V4.1.

---
Machine-readable: [`catalog/models/recraft/remove-background.json`](../../../catalog/models/recraft/remove-background.json) · Store page: https://www.sandbase.ai/model/recraft/remove-background
