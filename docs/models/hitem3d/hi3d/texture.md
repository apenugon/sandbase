# Hitem3D Hi3D Texture API: pricing, parameters and code examples

`hitem3d/hi3d/texture` · image generation model · Hitem3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/hitem3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Ftexture#inspect)

**Price:** $0.2 per call · **Modes:** async

Hi3D Texture by Hitem3D adds textures to an untextured GLB model using a reference image. It uses the v1.5 texture models.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hitem3d%2Fhi3d%2Ftexture#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hitem3d%2Fhi3d%2Ftexture#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hitem3d/hi3d/texture", "image": "https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/24dabdc3-0dee-40c8-b5b3-a4433574aa59.png", "model_url": "https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/b28d2ada-8f0f-43c0-ae09-ce44d9c4a506.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hitem3d/hi3d/texture', {'image': 'https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/24dabdc3-0dee-40c8-b5b3-a4433574aa59.png', 'model_url': 'https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/b28d2ada-8f0f-43c0-ae09-ce44d9c4a506.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hitem3d/hi3d/texture", {
  "image": "https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/24dabdc3-0dee-40c8-b5b3-a4433574aa59.png",
  "model_url": "https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/b28d2ada-8f0f-43c0-ae09-ce44d9c4a506.glb"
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
	result, err := c.Run(ctx, "hitem3d/hi3d/texture", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/24dabdc3-0dee-40c8-b5b3-a4433574aa59.png",
		"model_url": "https://static.sandbase.ai/examples/c4501277-43f5-4c6a-ae4b-4f56d42ca2f3/input/b28d2ada-8f0f-43c0-ae09-ce44d9c4a506.glb",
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
| `image` | string | yes | Reference image URL used to texture the model. PNG, JPEG and WebP, up to 20MB.  |
| `version` | string |  | Texture model version. one of: `hitem3dv1.5`, `scene-portraitv1.5`; default `"hitem3dv1.5"` |
| `model_url` | string | yes | URL of the GLB geometry model to texture (e.g. Hi3D image-to-3d output with texture off).  |
| `resolution` | string |  | Texture resolution. hitem3dv1.5 accepts 512, 1024, 1536, 1536pro; scene-portraitv1.5 accepts 1536. Uses the model's recommended value when unset. one of: `512`, `1024`, `1536`, `1536pro` |
| `export_format` | string |  | File format of the generated model. one of: `glb`, `obj`, `stl`, `fbx`, `usdz`; default `"glb"` |

## Details

Hi3D Texture by Hitem3D adds textures to an untextured GLB model using a reference image. It uses the v1.5 texture models.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the GLB geometry model to texture (e.g. Hi3D image-to-3d output with texture off). |
| `image` | image URL, required | — | Reference image URL used to texture the model. PNG, JPEG and WebP, up to 20MB. |
| `version` | `hitem3dv1.5` / `scene-portraitv1.5` | `hitem3dv1.5` | Texture model version. |
| `resolution` | `512` / `1024` / `1536` / `1536pro` | — | Texture resolution. hitem3dv1.5 accepts 512, 1024, 1536, 1536pro; scene-portraitv1.5 accepts 1536. Uses the model's recommended value when unset. |
| `export_format` | `glb` / `obj` / `stl` / `fbx` / `usdz` | `glb` | File format of the generated model. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
### Billing
$0.20 per request.
Failed runs are not charged.
### Also on SandBase
Other Hitem3D 3D endpoints: [`hitem3d/hi3d/image-to-3d`](image-to-3d.md), [`hitem3d/hi3d/multi-view-to-3d`](multi-view-to-3d.md), [`hitem3d/hi3d/multicolor`](multicolor.md), [`hitem3d/hi3d/split`](split.md).

---
Machine-readable: [`catalog/models/hitem3d/hi3d/texture.json`](../../../../catalog/models/hitem3d/hi3d/texture.json) · Store page: https://www.sandbase.ai/model/hitem3d/hi3d/texture
