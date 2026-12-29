# Midjourney V7 Pan API: pricing, parameters and code examples

`midjourney/midjourney-v7/pan` · image generation model · Midjourney · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/midjourney.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=midjourney%2Fmidjourney-v7%2Fpan#inspect)

**Price:** $0.089 per run · **Modes:** async

Midjourney V7 Pan extends one image from an earlier Midjourney V7 prediction in a chosen direction.

## Pricing

- **$0.089 per run** (USD)
- Formula: `0.089`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v7%2Fpan#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=midjourney%2Fmidjourney-v7%2Fpan#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "midjourney/midjourney-v7/pan", "direction": "right", "prediction_id": "6e193d90-61d5-49a0-b3b2-6c12d8573541", "prompt": "the cove continues with a small sandy beach", "scale": 1.8}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('midjourney/midjourney-v7/pan', {'direction': 'right', 'prediction_id': '6e193d90-61d5-49a0-b3b2-6c12d8573541', 'prompt': 'the cove continues with a small sandy beach', 'scale': 1.8})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("midjourney/midjourney-v7/pan", {
  "direction": "right",
  "prediction_id": "6e193d90-61d5-49a0-b3b2-6c12d8573541",
  "prompt": "the cove continues with a small sandy beach",
  "scale": 1.8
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
	result, err := c.Run(ctx, "midjourney/midjourney-v7/pan", sandbase.Params{
		"direction": "right",
		"prediction_id": "6e193d90-61d5-49a0-b3b2-6c12d8573541",
		"prompt": "the cove continues with a small sandy beach",
		"scale": 1.8,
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
| `scale` | number |  | Extension ratio along the chosen direction. default `1.5`; range 1.1–3 |
| `prompt` | string |  | Optional prompt for the extended area.  |
| `direction` | string |  | Side to extend. one of: `down`, `right`, `up`, `left`; default `"down"` |
| `image_number` | integer |  | Which image of the source prediction to use (0-3). default `0`; range 0–3 |
| `prediction_id` | string | yes | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source.  |

## Details

Midjourney V7 Pan extends one image from an earlier Midjourney V7 prediction in a chosen direction.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Up to 8,192 characters. Optional prompt for the extended area. |
| `prediction_id` | string, required | — | ID of a completed Midjourney V7 prediction from your organization (the `id` returned by /v1/run). The selected image of that prediction is used as the source. |
| `image_number` | integer 0-3 | `0` | Which image of the source prediction to use (0-3). |
| `direction` | `down` / `right` / `up` / `left` | `down` | Side to extend. |
| `scale` | number 1.1-3.0 | `1.5` | Extension ratio along the chosen direction. |

### Billing

Billed per request, not per image.

| Mode | Price |
|---|---|
| Per request | $0.089 |

Failed runs are not charged.

### Prompting

- `prediction_id` is the `id` of a completed prediction of: `midjourney/midjourney-v7`, `midjourney/midjourney-v7/variation`, `midjourney/midjourney-v7/remix`, `midjourney/midjourney-v7/edit`, `midjourney/midjourney-v7/pan`, `midjourney/midjourney-v7/outpaint`. It must belong to your organization.
- `image_number` picks one of the 4 images of that result (0-3).

### Limits

- Output: 4 images per request. Midjourney moderates each image, so you may receive fewer; the run is still billed if at least one image passes.
- Output links are valid for 7 days. Save results you want to keep.

### Also on SandBase

- [`midjourney/midjourney-v7`](../midjourney-v7.md): Midjourney V7
- [`midjourney/midjourney-v7/variation`](variation.md): Midjourney V7 Variation
- [`midjourney/midjourney-v7/remix`](remix.md): Midjourney V7 Remix
- [`midjourney/midjourney-v7/edit`](edit.md): Midjourney V7 Canvas Edit
- [`midjourney/midjourney-v7/retexture`](retexture.md): Midjourney V7 Retexture
- [`midjourney/midjourney-v7/upload-paint`](upload-paint.md): Midjourney V7 Upload Paint
- [`midjourney/midjourney-v7/remove-bg`](remove-bg.md): Midjourney V7 Remove Background
- [`midjourney/midjourney-v7/upscale`](upscale.md): Midjourney V7 Upscale

---
Machine-readable: [`catalog/models/midjourney/midjourney-v7/pan.json`](../../../../catalog/models/midjourney/midjourney-v7/pan.json) · Store page: https://www.sandbase.ai/model/midjourney/midjourney-v7/pan
