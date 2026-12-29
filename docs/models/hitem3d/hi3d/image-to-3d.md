# Hitem3D Hi3D Image to 3D API: pricing, parameters and code examples

`hitem3d/hi3d/image-to-3d` · image generation model · Hitem3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/hitem3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fimage-to-3d#inspect)

**Price:** $0.4–$0.9 per run in these examples (actual price may fall outside this range) · **Modes:** async

Hi3D by Hitem3D generates a 3D model from a single image, with a selectable model version (v1.5, v2.0, v2.1, or portrait-tuned variants) and resolution tier.

## Pricing

- Depends on parameters (`params.enable_pbr`, `params.enable_texture`, `params.resolution`, `params.version`).

| parameters | USD |
|---|---|
| defaults | 0.9 |
| enable_pbr=false | 0.8 |
| enable_pbr=true | 0.9 |
| enable_texture=false | 0.6 |
| enable_texture=true | 0.9 |
| resolution="512" | 0.4 |
| resolution="1024" | 0.5 |
| resolution="1536" | 0.7 |
| resolution="1536pro" | 0.9 |
| resolution="1536fast" | 0.5 |
| resolution="1536profast" | 0.5 |
| version="hitem3dv1.5" | 0.8 |
| version="hitem3dv2.0" | 0.9 |
| version="hitem3dv2.1" | 0.9 |
| version="scene-portraitv1.5" | 0.6 |
| version="scene-portraitv2.0" | 0.9 |
| version="scene-portraitv2.1" | 0.9 |

Formula: see the JSON record.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hitem3d%2Fhi3d%2Fimage-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hitem3d%2Fhi3d%2Fimage-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

**Input combinations**

- With version hitem3dv2.1 or no version, resolution must be one of 1536fast, 1536pro if set.
- With version hitem3dv1.5, resolution must be one of 512, 1024, 1536, 1536pro if set.
- With version hitem3dv2.0, resolution must be one of 512, 1024, 1536, 1536pro if set.
- With version scene-portraitv1.5, resolution must be one of 1536 if set.
- With version scene-portraitv2.0, resolution must be one of 1536pro if set.
- With version scene-portraitv2.1, resolution must be one of 1536profast, 1536pro if set.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hitem3d/hi3d/image-to-3d", "image": "https://static.sandbase.ai/examples/6fda1575-fd88-4b4d-b090-7587939292a0/input/a4f2ccb4-33d6-4056-917c-05cb450f5a9a.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hitem3d/hi3d/image-to-3d', {'image': 'https://static.sandbase.ai/examples/6fda1575-fd88-4b4d-b090-7587939292a0/input/a4f2ccb4-33d6-4056-917c-05cb450f5a9a.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hitem3d/hi3d/image-to-3d", {
  "image": "https://static.sandbase.ai/examples/6fda1575-fd88-4b4d-b090-7587939292a0/input/a4f2ccb4-33d6-4056-917c-05cb450f5a9a.png"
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
	result, err := c.Run(ctx, "hitem3d/hi3d/image-to-3d", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/6fda1575-fd88-4b4d-b090-7587939292a0/input/a4f2ccb4-33d6-4056-917c-05cb450f5a9a.png",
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
| `image` | string | yes | Input image URL. PNG, JPEG and WebP, up to 20MB.  |
| `version` | string |  | Model version. hitem3d* are general models; scene-portrait* are tuned for portraits and characters. one of: `hitem3dv1.5`, `hitem3dv2.0`, `hitem3dv2.1`, `scene-portraitv1.5`, `scene-portraitv2.0`, `scene-portraitv2.1`; default `"hitem3dv2.1"` |
| `enable_pbr` | boolean |  | Generate PBR material maps with the texture (v2.0 and above; billed add-on). default `true` |
| `face_count` | integer |  | Target face count. Uses the recommended count for the resolution when unset. range 100000–2000000 |
| `resolution` | string |  | Generation resolution; supported values depend on the model: v1.5/v2.0 accept 512, 1024, 1536, 1536pro; v2.1 accepts 1536fast, 1536pro; scene-portraitv1.5 accepts 1536; scene-portraitv2.0 accepts 1536pro;… one of: `512`, `1024`, `1536`, `1536pro`, `1536fast`, `1536profast` |
| `export_format` | string |  | File format of the generated model. one of: `glb`, `obj`, `stl`, `fbx`, `usdz`; default `"glb"` |
| `enable_texture` | boolean |  | Generate textures in addition to geometry. When false, only the geometry mesh is generated (cheaper). default `true` |

## Details

Hi3D by Hitem3D generates a 3D model from a single image, with a selectable model version (v1.5, v2.0, v2.1, or portrait-tuned variants) and resolution tier.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Input image URL. PNG, JPEG and WebP, up to 20MB. |
| `version` | `hitem3dv1.5` / `hitem3dv2.0` / `hitem3dv2.1` / `scene-portraitv1.5` / `scene-portraitv2.0` / `scene-portraitv2.1` | `hitem3dv2.1` | Model version. hitem3d* are general models; scene-portrait* are tuned for portraits and characters. |
| `resolution` | `512` / `1024` / `1536` / `1536pro` / `1536fast` / `1536profast` | — | Generation resolution; supported values depend on the model: v1.5/v2.0 accept 512, 1024, 1536, 1536pro; v2.1 accepts 1536fast, 1536pro; scene-portraitv1.5 accepts 1536; scene-portraitv2.0 accepts 1536pro; scene-portraitv2.1 accepts 1536profast, 1536pro. Uses the model's recommended value when unset. |
| `enable_texture` | boolean | `true` | Generate textures in addition to geometry. When false, only the geometry mesh is generated (cheaper). |
| `enable_pbr` | boolean | `true` | Generate PBR material maps with the texture (v2.0 and above; billed add-on). |
| `face_count` | integer 100000–2000000 | — | Target face count. Uses the recommended count for the resolution when unset. |
| `export_format` | `glb` / `obj` / `stl` / `fbx` / `usdz` | `glb` | File format of the generated model. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
### Billing
$0.90 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| enable_pbr on | $0.90 |
| enable_pbr off | $0.80 |
| enable_texture on | $0.90 |
| enable_texture off | $0.60 |
| resolution unset | $0.90 |
| resolution = 512 | $0.40 |
| resolution = 1024 | $0.50 |
| resolution = 1536 | $0.70 |
| resolution = 1536pro | $0.90 |
| resolution = 1536fast | $0.50 |
| resolution = 1536profast | $0.50 |
| version = hitem3dv1.5 | $0.80 |
| version = hitem3dv2.0 | $0.90 |
| version = hitem3dv2.1 | $0.90 |
| version = scene-portraitv1.5 | $0.60 |
| version = scene-portraitv2.0 | $0.90 |
| version = scene-portraitv2.1 | $0.90 |
Failed runs are not charged.
### Also on SandBase
Other Hitem3D 3D endpoints: [`hitem3d/hi3d/multi-view-to-3d`](multi-view-to-3d.md), [`hitem3d/hi3d/multicolor`](multicolor.md), [`hitem3d/hi3d/split`](split.md), [`hitem3d/hi3d/texture`](texture.md).

---
Machine-readable: [`catalog/models/hitem3d/hi3d/image-to-3d.json`](../../../../catalog/models/hitem3d/hi3d/image-to-3d.json) · Store page: https://www.sandbase.ai/model/hitem3d/hi3d/image-to-3d
