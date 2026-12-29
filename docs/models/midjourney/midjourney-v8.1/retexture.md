# Midjourney V8.1 Retexture API: pricing, parameters and code examples

`midjourney/midjourney-v8.1/retexture` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/midjourney.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v8.1%2Fretexture#inspect)

**Price:** $0.133 per run · **Modes:** async

Midjourney V8.1 Retexture changes the materials, lighting and style of any image while keeping its structure.

## Pricing

- **$0.133 per run** (USD)
- Formula: `0.133`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v8.1%2Fretexture#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v8.1%2Fretexture#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v8.1/retexture", "image": "https://static.sandbase.ai/examples/4f2c4643-fd2f-4a5f-98f0-41b3a1430360/input/3a57104b-ae61-4d8b-b255-61c6f12b8ff9.png", "prompt": "Retexture the lounge chair in polished chrome and black leather"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v8.1/retexture', {'image': 'https://static.sandbase.ai/examples/4f2c4643-fd2f-4a5f-98f0-41b3a1430360/input/3a57104b-ae61-4d8b-b255-61c6f12b8ff9.png', 'prompt': 'Retexture the lounge chair in polished chrome and black leather'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("midjourney/midjourney-v8.1/retexture", {
  "image": "https://static.sandbase.ai/examples/4f2c4643-fd2f-4a5f-98f0-41b3a1430360/input/3a57104b-ae61-4d8b-b255-61c6f12b8ff9.png",
  "prompt": "Retexture the lounge chair in polished chrome and black leather"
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
	result, err := c.Run(ctx, "midjourney/midjourney-v8.1/retexture", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/4f2c4643-fd2f-4a5f-98f0-41b3a1430360/input/3a57104b-ae61-4d8b-b255-61c6f12b8ff9.png",
		"prompt": "Retexture the lounge chair in polished chrome and black leather",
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

Midjourney V8.1 Retexture changes the materials, lighting and style of any image while keeping its structure.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image file or URL. PNG, JPG, WEBP or GIF; the URL must be publicly reachable. |
| `prompt` | string, required | — | Up to 1,024 characters. New materials, lighting and style; the image structure is kept. |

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

- [`midjourney/midjourney-v8.1`](../midjourney-v8.1.md): Midjourney V8.1
- [`midjourney/midjourney-v8.1/variation`](variation.md): Midjourney V8.1 Variation
- [`midjourney/midjourney-v8.1/remix`](remix.md): Midjourney V8.1 Remix
- [`midjourney/midjourney-v8.1/edit`](edit.md): Midjourney V8.1 Canvas Edit
- [`midjourney/midjourney-v8.1/upload-paint`](upload-paint.md): Midjourney V8.1 Upload Paint
- [`midjourney/midjourney-v8.1/remove-bg`](remove-bg.md): Midjourney V8.1 Remove Background

---
Machine-readable: [`catalog/models/midjourney/midjourney-v8.1/retexture.json`](../../../../catalog/models/midjourney/midjourney-v8.1/retexture.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v8.1/retexture
