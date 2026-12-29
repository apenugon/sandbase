# Midjourney V8.2 Retexture API: pricing, parameters and code examples

`midjourney/midjourney-v8.2/retexture` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/midjourney.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.2%2Fretexture#inspect)

**Price:** $0.133 per run · **Modes:** async

Midjourney V8.2 Retexture changes the materials, lighting and style of any image while keeping its structure.

## Pricing

- **$0.133 per run** (USD)
- Formula: `0.133`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v8.2%2Fretexture#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v8.2%2Fretexture#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v8.2/retexture", "image": "https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png", "prompt": "Retexture the backpack as woven rattan with brass buckles, warm studio light"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.2/retexture', {'image': 'https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png', 'prompt': 'Retexture the backpack as woven rattan with brass buckles, warm studio light'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("midjourney/midjourney-v8.2/retexture", {
  "image": "https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png",
  "prompt": "Retexture the backpack as woven rattan with brass buckles, warm studio light"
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
	result, err := c.Run(ctx, "midjourney/midjourney-v8.2/retexture", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/01989c48-6c33-4452-94e7-c40804775998/input/a680d6aa-1065-4aad-90f5-5311833a4fa3.png",
		"prompt": "Retexture the backpack as woven rattan with brass buckles, warm studio light",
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
| `image` | string | yes | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable.  |
| `prompt` | string | yes | New materials, lighting and style; the image structure is kept.  |

## Details

Midjourney V8.2 Retexture changes the materials, lighting and style of any image while keeping its structure.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable. |
| `prompt` | string, required | — | Up to 8,100 characters. New materials, lighting and style; the image structure is kept. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.133 |

Failed runs are not charged.

### Prompting

- The image URL must be public and load within about 10 seconds; images hosted outside fast CDNs often fail.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- [`midjourney/midjourney-v8.2`](../midjourney-v8.2.md): Midjourney V8.2
- [`midjourney/midjourney-v8.2/variation`](variation.md): Midjourney V8.2 Variation
- [`midjourney/midjourney-v8.2/remix`](remix.md): Midjourney V8.2 Remix
- [`midjourney/midjourney-v8.2/edit`](edit.md): Midjourney V8.2 Canvas Edit
- [`midjourney/midjourney-v8.2/upload-paint`](upload-paint.md): Midjourney V8.2 Upload Paint
- [`midjourney/midjourney-v8.2/remove-bg`](remove-bg.md): Midjourney V8.2 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.2/retexture.json`](../../../../catalog/models/midjourney/midjourney-v8.2/retexture.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.2/retexture
