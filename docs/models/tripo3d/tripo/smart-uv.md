# Tripo Smart UV API: pricing, parameters and code examples

`tripo3d/tripo/smart-uv` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fsmart-uv#inspect)

**Price:** $0.2 per call · **Modes:** async

Tripo Smart UV unwraps an existing 3D model into a clean UV layout, optionally baking the textures onto it.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fsmart-uv#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fsmart-uv#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/smart-uv", "bake": true, "compress": "geometry", "model_url": "https://static.sandbase.ai/examples/c4dd9478-a049-4881-832a-12d5d5dcd7bc/input/019c1f3c-59bf-4552-8b30-8e25d3a2bac2.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/smart-uv', {'bake': True, 'compress': 'geometry', 'model_url': 'https://static.sandbase.ai/examples/c4dd9478-a049-4881-832a-12d5d5dcd7bc/input/019c1f3c-59bf-4552-8b30-8e25d3a2bac2.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/smart-uv", {
  "bake": true,
  "compress": "geometry",
  "model_url": "https://static.sandbase.ai/examples/c4dd9478-a049-4881-832a-12d5d5dcd7bc/input/019c1f3c-59bf-4552-8b30-8e25d3a2bac2.glb"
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
	result, err := c.Run(ctx, "tripo3d/tripo/smart-uv", sandbase.Params{
		"bake": true,
		"compress": "geometry",
		"model_url": "https://static.sandbase.ai/examples/c4dd9478-a049-4881-832a-12d5d5dcd7bc/input/019c1f3c-59bf-4552-8b30-8e25d3a2bac2.glb",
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
| `bake` | boolean |  | Bake the existing textures onto the new UVs. false returns UVs only. default `true` |
| `compress` | string |  | geometry applies meshopt compression to reduce file size. one of: `geometry` |
| `model_url` | string | yes | URL of the input 3D model, up to 80,000 triangles (a quad counts as 2).  |
| `export_orientation` | string |  | Forward axis of the exported model. Leave unset if you will post-process the model. one of: `+x`, `-x`, `+y`, `-y` |

## Details

Tripo Smart UV unwraps an existing 3D model into a clean UV layout, optionally baking the textures onto it.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the input 3D model, up to 80,000 triangles (a quad counts as 2). |
| `bake` | boolean | `true` | Bake the existing textures onto the new UVs. false returns UVs only. |
| `export_orientation` | `+x` / `-x` / `+y` / `-y` | — | Forward axis of the exported model. Leave unset if you will post-process the model. |
| `compress` | `geometry` | — | geometry applies meshopt compression to reduce file size. |
### Output
- `url`: GLB with the new UVs.
- `uv_render`: UV atlas preview.
### Billing
$0.20 per model.
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/smart-uv.json`](../../../../catalog/models/tripo3d/tripo/smart-uv.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/smart-uv
