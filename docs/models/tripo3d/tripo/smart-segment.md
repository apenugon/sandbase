# Tripo Smart Segment API: pricing, parameters and code examples

`tripo3d/tripo/smart-segment` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fsmart-segment#inspect)

**Price:** $0.55–$0.85 per run in these examples (actual price may fall outside this range) · **Modes:** async

Tripo Smart Segment splits an image or a 3D model into named semantic parts, returning a segmented 3D model and a part mask.

## Pricing

- Depends on parameters (`params.seg_type`).

| parameters | USD |
|---|---|
| seg_type="image" | 0.85 |
| seg_type="model" | 0.55 |

Formula: `(params.seg_type ?? "image") == "model" ? 0.55 : 0.85`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fsmart-segment#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fsmart-segment#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/smart-segment", "granularity": "coarse", "hint": "solar panels, dish antenna, main body", "model_url": "https://static.sandbase.ai/examples/a9942c48-5b8e-4290-a8ee-d7b802091730/input/fc3d58b6-494e-4d56-9093-3a6ec20e6f2a.glb", "seg_type": "model"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/smart-segment', {'granularity': 'coarse', 'hint': 'solar panels, dish antenna, main body', 'model_url': 'https://static.sandbase.ai/examples/a9942c48-5b8e-4290-a8ee-d7b802091730/input/fc3d58b6-494e-4d56-9093-3a6ec20e6f2a.glb', 'seg_type': 'model'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/smart-segment", {
  "granularity": "coarse",
  "hint": "solar panels, dish antenna, main body",
  "model_url": "https://static.sandbase.ai/examples/a9942c48-5b8e-4290-a8ee-d7b802091730/input/fc3d58b6-494e-4d56-9093-3a6ec20e6f2a.glb",
  "seg_type": "model"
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
	result, err := c.Run(ctx, "tripo3d/tripo/smart-segment", sandbase.Params{
		"granularity": "coarse",
		"hint": "solar panels, dish antenna, main body",
		"model_url": "https://static.sandbase.ai/examples/a9942c48-5b8e-4290-a8ee-d7b802091730/input/fc3d58b6-494e-4d56-9093-3a6ec20e6f2a.glb",
		"seg_type": "model",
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
| `hint` | string |  | Optional text naming the parts you want.  |
| `image` | string |  | Input image when seg_type is image.  |
| `seg_type` | string | yes | image segments an image and builds a segmented 3D model; model segments an existing GLB. one of: `image`, `model`; default `"image"` |
| `model_url` | string |  | Input GLB when seg_type is model.  |
| `transform` | array |  | Model transform as a column-major 4x4 matrix (16 numbers). Used when seg_type is model; identity when unset.  |
| `granularity` | string |  | How finely to split. one of: `coarse`, `medium`, `fine`; default `"medium"` |

## Details

Tripo Smart Segment splits an image or a 3D model into named semantic parts, returning a segmented 3D model and a part mask.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `seg_type` | `image` / `model`, required | `image` | image segments an image and builds a segmented 3D model; model segments an existing GLB. |
| `image` | string | — | Input image when seg_type is image. |
| `model_url` | string | — | Input GLB when seg_type is model. |
| `granularity` | `coarse` / `medium` / `fine` | `medium` | How finely to split. |
| `hint` | string | — | Optional text naming the parts you want. |
| `transform` | array | — | Model transform as a column-major 4x4 matrix (16 numbers). Used when seg_type is model; identity when unset. |
### Output
- `url`: Segmented GLB, one node per part.
- `mask`: Part mask image.
- `parts`: Comma-separated part names.
### Billing
| seg_type | Price |
|---|---|
| image | $0.85 |
| model | $0.55 |
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/smart-segment.json`](../../../../catalog/models/tripo3d/tripo/smart-segment.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/smart-segment
