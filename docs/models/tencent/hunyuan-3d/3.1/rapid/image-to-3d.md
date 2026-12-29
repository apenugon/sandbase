# Hunyuan 3D 3.1 Rapid Image to 3D API: pricing, parameters and code examples

`tencent/hunyuan-3d/3.1/rapid/image-to-3d` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Frapid%2Fimage-to-3d#inspect)

**Price:** $0.3–$0.5 per run in these examples (actual price may fall outside this range) · **Modes:** async

Hunyuan 3D 3.1 Rapid by Tencent quickly turns a single image into a textured or geometry-only 3D model.

## Pricing

- Depends on parameters (`params.enable_pbr`).

| parameters | USD |
|---|---|
| enable_pbr=false | 0.3 |
| enable_pbr=true | 0.5 |

Formula: `(params.enable_pbr ?? false) ? 0.50 : 0.30`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Frapid%2Fimage-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Frapid%2Fimage-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.1/rapid/image-to-3d", "image": "https://static.sandbase.ai/examples/c1cfc6e7-b75c-4fe7-b4f4-6b4b0d279221/input/9f0154d8-af20-49a4-8a12-83f61d74315e.png"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/3.1/rapid/image-to-3d', {'image': 'https://static.sandbase.ai/examples/c1cfc6e7-b75c-4fe7-b4f4-6b4b0d279221/input/9f0154d8-af20-49a4-8a12-83f61d74315e.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/3.1/rapid/image-to-3d", {
  "image": "https://static.sandbase.ai/examples/c1cfc6e7-b75c-4fe7-b4f4-6b4b0d279221/input/9f0154d8-af20-49a4-8a12-83f61d74315e.png"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/3.1/rapid/image-to-3d", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/c1cfc6e7-b75c-4fe7-b4f4-6b4b0d279221/input/9f0154d8-af20-49a4-8a12-83f61d74315e.png",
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
| `image` | string | yes | Front view image URL. 128-5000px, max 8MB, JPG/PNG/WEBP. Works best with a single object on a simple background.  |
| `enable_pbr` | boolean |  | Generate PBR materials (metallic, roughness, normal maps). Ignored when Geometry Only is on. default `false` |
| `enable_geometry` | boolean |  | Generate a geometry-only white model without textures. default `false` |

## Details

Hunyuan 3D 3.1 Rapid by Tencent quickly turns a single image into a textured or geometry-only 3D model.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Front view image URL. 128-5000px, max 8MB, JPG/PNG/WEBP. Works best with a single object on a simple background. |
| `enable_pbr` | boolean | `false` | Generate PBR materials (metallic, roughness, normal maps). Ignored when Geometry Only is on. |
| `enable_geometry` | boolean | `false` | Generate a geometry-only white model without textures. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
### Billing
Tencent list price: $0.30 per request; PBR adds $0.20.

| Option | Price |
|---|---|
| Default | $0.30 |
| enable_pbr on | $0.50 |
Failed runs are not charged.

### Also on SandBase
Other Tencent 3D endpoints: [`tencent/hunyuan-3d/3.0/image-to-3d`](../../3.0/image-to-3d.md), [`tencent/hunyuan-3d/3.1/part`](../part.md), [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](../pro/image-to-3d.md), [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](../pro/text-to-3d.md).

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/3.1/rapid/image-to-3d.json`](../../../../../../catalog/models/tencent/hunyuan-3d/3.1/rapid/image-to-3d.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/3.1/rapid/image-to-3d
