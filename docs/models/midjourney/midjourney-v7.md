# Midjourney V7 API: pricing, parameters and code examples

`midjourney/midjourney-v7` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/midjourney.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7#inspect)

**Price:** $0.044–$0.177 per run in these examples (actual price may fall outside this range) · **Modes:** async

Midjourney V7 text-to-image and image-prompt generation with native Midjourney prompt parameters.

## Pricing

- Depends on parameters (`params.speed`).

| parameters | USD |
|---|---|
| speed="draft" | 0.044 |
| speed="fast" | 0.089 |
| speed="turbo" | 0.177 |

Formula: `(params.speed ?? "fast") == "draft" ? 0.044 : ((params.speed ?? "fast") == "turbo" ? 0.177 : 0.089)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v7#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v7#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v7", "prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9", "speed": "turbo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7', {'prompt': 'Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9', 'speed': 'turbo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("midjourney/midjourney-v7", {
  "prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9",
  "speed": "turbo"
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
	result, err := c.Run(ctx, "midjourney/midjourney-v7", sandbase.Params{
		"prompt": "Isometric miniature diorama of a tiny French bakery with croissants in the window, tilt-shift, soft pastel colours --ar 16:9",
		"speed": "turbo",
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
| `speed` | string |  | draft is cheapest, turbo is the fastest and costs about 2x fast. one of: `draft`, `fast`, `turbo`; default `"fast"` |
| `prompt` | string | yes | Text prompt with native Midjourney parameters such as --ar 16:9 --s 500. Put image URLs at the start for image prompts.  |

## Details

Midjourney V7 text-to-image and image-prompt generation with native Midjourney prompt parameters.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 8,192 characters. Text prompt with native Midjourney parameters such as --ar 16:9 --s 500. Put image URLs at the start for image prompts. |
| `speed` | `draft` / `fast` / `turbo` | `fast` | draft is cheapest, turbo is the fastest and costs about 2x fast. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Draft | $0.044 |
| Fast | $0.089 |
| Turbo | $0.177 |

Failed runs are not charged.

### Prompting

- Write native Midjourney syntax in the prompt: `--ar 16:9`, `--s 500`, `--chaos 15`, `--sref <url>`, `--seed`.
- Image prompts: put public image URLs at the start of the prompt. One image needs text after it.
- Speed and quality are request fields; `--v`, `--niji`, `--fast`, `--hd` in the prompt are ignored.

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- [`midjourney/midjourney-v7/variation`](midjourney-v7/variation.md): Midjourney V7 Variation
- [`midjourney/midjourney-v7/remix`](midjourney-v7/remix.md): Midjourney V7 Remix
- [`midjourney/midjourney-v7/edit`](midjourney-v7/edit.md): Midjourney V7 Canvas Edit
- [`midjourney/midjourney-v7/retexture`](midjourney-v7/retexture.md): Midjourney V7 Retexture
- [`midjourney/midjourney-v7/upload-paint`](midjourney-v7/upload-paint.md): Midjourney V7 Upload Paint
- [`midjourney/midjourney-v7/remove-bg`](midjourney-v7/remove-bg.md): Midjourney V7 Remove Background
- [`midjourney/midjourney-v7/upscale`](midjourney-v7/upscale.md): Midjourney V7 Upscale
- [`midjourney/midjourney-v7/enhance`](midjourney-v7/enhance.md): Midjourney V7 Enhance

---
Machine-readable: [`catalog/models/midjourney/midjourney-v7.json`](../../../catalog/models/midjourney/midjourney-v7.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7
