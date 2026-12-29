# Hitem3D Hi3D 3.0 Multi-view to 3D API: pricing, parameters and code examples

`hitem3d/hi3d/v3.0/multi-view-to-3d` · image generation model · Hitem3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/hitem3d.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hitem3d%2Fhi3d%2Fv3.0%2Fmulti-view-to-3d#inspect)

**Price:** $2.16–$10.92 per run in these examples (actual price may fall outside this range) · **Modes:** async

Hi3D 3.0 by Hitem3D reconstructs a detailed 3D model at 2048³ resolution from a front view plus optional back, left and right views.

## Pricing

- Depends on parameters (`params.enable_pbr`, `params.enable_texture`, `params.resolution`).

| parameters | USD |
|---|---|
| enable_pbr=false, enable_texture=false, resolution="2048quality" | 2.16 |
| enable_pbr=false, enable_texture=false, resolution="2048master" | 10.56 |
| enable_pbr=false, enable_texture=true, resolution="2048quality" | 2.4 |
| enable_pbr=false, enable_texture=true, resolution="2048master" | 10.8 |
| enable_pbr=true, enable_texture=false, resolution="2048quality" | 2.16 |
| enable_pbr=true, enable_texture=false, resolution="2048master" | 10.56 |
| enable_pbr=true, enable_texture=true, resolution="2048quality" | 2.52 |
| enable_pbr=true, enable_texture=true, resolution="2048master" | 10.92 |

Formula: `((params.resolution ?? "2048quality") == "2048master" ? 10.56 : 2.16) + ((params.enable_texture ?? true) ? ((params.enable_pbr ?? true) ? 0.36 : 0.24) : 0.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hitem3d%2Fhi3d%2Fv3.0%2Fmulti-view-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hitem3d%2Fhi3d%2Fv3.0%2Fmulti-view-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hitem3d/hi3d/v3.0/multi-view-to-3d", "back_image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/798f8f92-cbec-47bd-b029-931811385a77.png", "image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/4f605729-85d6-44df-b1f5-3ea1242c45ea.png", "left_image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/3cdf51d4-96b7-46db-b833-2d35a54cd091.png"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hitem3d/hi3d/v3.0/multi-view-to-3d', {'back_image': 'https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/798f8f92-cbec-47bd-b029-931811385a77.png', 'image': 'https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/4f605729-85d6-44df-b1f5-3ea1242c45ea.png', 'left_image': 'https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/3cdf51d4-96b7-46db-b833-2d35a54cd091.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hitem3d/hi3d/v3.0/multi-view-to-3d", {
  "back_image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/798f8f92-cbec-47bd-b029-931811385a77.png",
  "image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/4f605729-85d6-44df-b1f5-3ea1242c45ea.png",
  "left_image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/3cdf51d4-96b7-46db-b833-2d35a54cd091.png"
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
	result, err := c.Run(ctx, "hitem3d/hi3d/v3.0/multi-view-to-3d", sandbase.Params{
		"back_image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/798f8f92-cbec-47bd-b029-931811385a77.png",
		"image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/4f605729-85d6-44df-b1f5-3ea1242c45ea.png",
		"left_image": "https://static.sandbase.ai/examples/db216f6f-671f-4fb5-bc57-8507406805ac/input/3cdf51d4-96b7-46db-b833-2d35a54cd091.png",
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
| `image` | string | yes | Front view image URL (PNG/JPEG/WebP, up to 20MB).  |
| `shading` | number |  | De-shading strength. default `0.5`; range 0–1 |
| `back_image` | string |  | Optional back view image URL.  |
| `enable_pbr` | boolean |  | Generate PBR material maps with the texture (billed add-on, ignored when texture is off). default `true` |
| `face_count` | integer |  | Target face count. Recommended 2,000,000 for 2048quality and 5,000,000 for 2048master. range 100000–5000000 |
| `left_image` | string |  | Optional left view image URL.  |
| `resolution` | string |  | 2048quality is the faster default; 2048master gives the highest quality. one of: `2048quality`, `2048master`; default `"2048quality"` |
| `right_image` | string |  | Optional right view image URL.  |
| `export_format` | string |  | File format of the generated model. one of: `glb`, `obj`, `stl`, `fbx`, `usdz`; default `"glb"` |
| `enable_texture` | boolean |  | Generate textures in addition to geometry. When false, only the geometry mesh is generated (cheaper). default `true` |

## Details

Hi3D 3.0 by Hitem3D reconstructs a detailed 3D model at 2048³ resolution from a front view plus optional back, left and right views.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Front view image URL (PNG/JPEG/WebP, up to 20MB). |
| `back_image` | image URL | — | Optional back view image URL. |
| `left_image` | image URL | — | Optional left view image URL. |
| `right_image` | image URL | — | Optional right view image URL. |
| `resolution` | `2048quality` / `2048master` | `2048quality` | 2048quality is the faster default; 2048master gives the highest quality. |
| `enable_texture` | boolean | `true` | Generate textures in addition to geometry. When false, only the geometry mesh is generated (cheaper). |
| `enable_pbr` | boolean | `true` | Generate PBR material maps with the texture (billed add-on, ignored when texture is off). |
| `face_count` | integer 100000–5000000 | — | Target face count. Recommended 2,000,000 for 2048quality and 5,000,000 for 2048master. |
| `shading` | number 0–1 | `0.5` | De-shading strength. |
| `export_format` | `glb` / `obj` / `stl` / `fbx` / `usdz` | `glb` | File format of the generated model. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
### Billing
$2.52 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| enable_pbr on | $2.52 |
| enable_pbr off | $2.40 |
| enable_texture on | $2.52 |
| enable_texture off | $2.16 |
| resolution = 2048quality | $2.52 |
| resolution = 2048master | $10.92 |
Failed runs are not charged.
### Also on SandBase
Other Hitem3D 3D endpoints: [`hitem3d/hi3d/image-to-3d`](../image-to-3d.md), [`hitem3d/hi3d/multi-view-to-3d`](../multi-view-to-3d.md), [`hitem3d/hi3d/multicolor`](../multicolor.md), [`hitem3d/hi3d/split`](../split.md).

---
Machine-readable: [`catalog/models/hitem3d/hi3d/v3.0/multi-view-to-3d.json`](../../../../../catalog/models/hitem3d/hi3d/v3.0/multi-view-to-3d.json) · Store page: https://www.sandbase.ai/model/hitem3d/hi3d/v3.0/multi-view-to-3d
