# Meshy Convert API: pricing, parameters and code examples

`meshy/convert` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meshy.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fconvert#inspect)

**Price:** $0.04 per call · **Modes:** async

Meshy Convert exports an existing 3D model to GLB, OBJ, FBX, STL, USDZ, BLEND or 3MF.

## Pricing

- **$0.04 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fconvert#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fconvert#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/convert", "format": "glb", "model_url": "https://static.sandbase.ai/examples/a371e5e4-7b44-4d5a-8811-528602691cf2/input/bcc4daf1-e924-42c6-99a9-2154a14aa1ab.fbx"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/convert', {'format': 'glb', 'model_url': 'https://static.sandbase.ai/examples/a371e5e4-7b44-4d5a-8811-528602691cf2/input/bcc4daf1-e924-42c6-99a9-2154a14aa1ab.fbx'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/convert", {
  "format": "glb",
  "model_url": "https://static.sandbase.ai/examples/a371e5e4-7b44-4d5a-8811-528602691cf2/input/bcc4daf1-e924-42c6-99a9-2154a14aa1ab.fbx"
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
	result, err := c.Run(ctx, "meshy/convert", sandbase.Params{
		"format": "glb",
		"model_url": "https://static.sandbase.ai/examples/a371e5e4-7b44-4d5a-8811-528602691cf2/input/bcc4daf1-e924-42c6-99a9-2154a14aa1ab.fbx",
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
| `format` | string |  | Output file format. one of: `glb`, `obj`, `fbx`, `stl`, `usdz`, `blend`, `3mf`; default `"fbx"` |
| `model_url` | string | yes | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI.  |

## Details

Meshy Convert exports an existing 3D model to GLB, OBJ, FBX, STL, USDZ, BLEND or 3MF.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI. |
| `format` | `glb` / `obj` / `fbx` / `stl` / `usdz` / `blend` / `3mf` | `"fbx"` | Output file format. |
### Output
- `url`: The converted model file.
### Billing
$0.04 per conversion.

---
Machine-readable: [`catalog/models/meshy/convert.json`](../../../catalog/models/meshy/convert.json) · Store page: https://www.sandbase.ai/model/meshy/convert
