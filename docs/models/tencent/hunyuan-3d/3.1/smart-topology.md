# Hunyuan 3D 3.1 Smart Topology API: pricing, parameters and code examples

`tencent/hunyuan-3d/3.1/smart-topology` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fsmart-topology#inspect)

**Price:** $1 per call · **Modes:** async

Hunyuan 3D 3.1 Smart Topology by Tencent retopologizes a GLB or OBJ model into a clean triangle or quad mesh at a chosen polygon density.

## Pricing

- **$1 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Fsmart-topology#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Fsmart-topology#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.1/smart-topology", "face_level": "medium", "model_url": "https://static.sandbase.ai/examples/9cd73737-f063-4149-ac9f-bd506c16510f/input/86997a00-d1d7-4132-bedd-69af5736f1a8.glb"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/3.1/smart-topology', {'face_level': 'medium', 'model_url': 'https://static.sandbase.ai/examples/9cd73737-f063-4149-ac9f-bd506c16510f/input/86997a00-d1d7-4132-bedd-69af5736f1a8.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/3.1/smart-topology", {
  "face_level": "medium",
  "model_url": "https://static.sandbase.ai/examples/9cd73737-f063-4149-ac9f-bd506c16510f/input/86997a00-d1d7-4132-bedd-69af5736f1a8.glb"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/3.1/smart-topology", sandbase.Params{
		"face_level": "medium",
		"model_url": "https://static.sandbase.ai/examples/9cd73737-f063-4149-ac9f-bd506c16510f/input/86997a00-d1d7-4132-bedd-69af5736f1a8.glb",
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
| `model_url` | string | yes | File or URL of the GLB or OBJ model to retopologize.  |
| `face_level` | string |  | Target polygon density: high keeps more detail, low gives fewer polygons. one of: `high`, `medium`, `low`; default `"medium"` |
| `polygon_type` | string |  | triangle: triangles only. quadrilateral: mixed quads and triangles. one of: `triangle`, `quadrilateral`; default `"triangle"` |
| `input_file_type` | string |  | Format of the input model. one of: `glb`, `obj`; default `"glb"` |

## Details

Hunyuan 3D 3.1 Smart Topology by Tencent retopologizes a GLB or OBJ model into a clean triangle or quad mesh at a chosen polygon density.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the GLB or OBJ model to retopologize. |
| `input_file_type` | `glb` / `obj` | `glb` | Format of the input model. |
| `polygon_type` | `triangle` / `quadrilateral` | `triangle` | triangle: triangles only. quadrilateral: mixed quads and triangles. |
| `face_level` | `high` / `medium` / `low` | `medium` | Target polygon density: high keeps more detail, low gives fewer polygons. |
### Output
- `url`: Retopologized model (GLB).
### Billing
$1.00 per request.
Failed runs are not charged.
### Also on SandBase
Other Tencent 3D endpoints: [`tencent/hunyuan-3d/3.0/image-to-3d`](../3.0/image-to-3d.md), [`tencent/hunyuan-3d/3.1/part`](part.md), [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](pro/image-to-3d.md), [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](pro/text-to-3d.md).

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/3.1/smart-topology.json`](../../../../../catalog/models/tencent/hunyuan-3d/3.1/smart-topology.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/3.1/smart-topology
