# Hunyuan 3D 3.0 Text to 3D API: pricing, parameters and code examples

`tencent/hunyuan-3d/v3/text-to-3d` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fv3%2Ftext-to-3d#inspect)

**Price:** $0.45–$0.9 per run in these examples (actual price may fall outside this range) · **Modes:** async

Hunyuan 3D 3.0 by Tencent generates a textured, low-poly, or geometry-only 3D model from a text prompt.

## Pricing

- Depends on parameters (`params.enable_pbr`, `params.generate_type`).

| parameters | USD |
|---|---|
| enable_pbr=false, generate_type="Normal" | 0.63 |
| enable_pbr=false, generate_type="LowPoly" | 0.72 |
| enable_pbr=false, generate_type="Geometry" | 0.45 |
| enable_pbr=true, generate_type="Normal" | 0.81 |
| enable_pbr=true, generate_type="LowPoly" | 0.9 |
| enable_pbr=true, generate_type="Geometry" | 0.63 |

Formula: `((params.generate_type ?? "Normal") == "LowPoly" ? 0.72 : (params.generate_type ?? "Normal") == "Geometry" ? 0.45 : 0.63) + ((params.enable_pbr ?? false) ? 0.18 : 0.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Fv3%2Ftext-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Fv3%2Ftext-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/v3/text-to-3d", "prompt": "A vintage red rotary telephone with a coiled cord"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/v3/text-to-3d', {'prompt': 'A vintage red rotary telephone with a coiled cord'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/v3/text-to-3d", {
  "prompt": "A vintage red rotary telephone with a coiled cord"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/v3/text-to-3d", sandbase.Params{
		"prompt": "A vintage red rotary telephone with a coiled cord",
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
| `prompt` | string | yes | Text description of the 3D object to generate. Up to 1024 characters.  |
| `enable_pbr` | boolean |  | Generate PBR materials (metallic, roughness, normal maps). Ignored for Geometry output. default `false` |
| `face_count` | integer |  | Target polygon face count (40,000-1,500,000). Leave empty for the default of 500,000. range 40000–1500000 |
| `polygon_type` | string |  | Polygon type. Only takes effect when Generate Type is LowPoly. one of: `triangle`, `quadrilateral`; default `"triangle"` |
| `generate_type` | string |  | Normal: textured model. LowPoly: polygon reduction. Geometry: white model without texture. one of: `Normal`, `LowPoly`, `Geometry`; default `"Normal"` |

## Details

Hunyuan 3D 3.0 by Tencent generates a textured, low-poly, or geometry-only 3D model from a text prompt.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of the 3D object to generate. Up to 1024 characters. |
| `generate_type` | `Normal` / `LowPoly` / `Geometry` | `Normal` | Normal: textured model. LowPoly: polygon reduction. Geometry: white model without texture. |
| `enable_pbr` | boolean | `false` | Generate PBR materials (metallic, roughness, normal maps). Ignored for Geometry output. |
| `face_count` | integer 40000–1500000 | — | Target polygon face count (40,000-1,500,000). Leave empty for the default of 500,000. |
| `polygon_type` | `triangle` / `quadrilateral` | `triangle` | Polygon type. Only takes effect when Generate Type is LowPoly. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
### Billing
$0.63 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| enable_pbr on | $0.81 |
| enable_pbr off | $0.63 |
| generate_type = Normal | $0.63 |
| generate_type = LowPoly | $0.72 |
| generate_type = Geometry | $0.45 |
Failed runs are not charged.
### Also on SandBase
Other Tencent 3D endpoints: [`tencent/hunyuan-3d/3.0/image-to-3d`](../3.0/image-to-3d.md), [`tencent/hunyuan-3d/3.1/part`](../3.1/part.md), [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](../3.1/pro/image-to-3d.md), [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](../3.1/pro/text-to-3d.md).

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/v3/text-to-3d.json`](../../../../../catalog/models/tencent/hunyuan-3d/v3/text-to-3d.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/v3/text-to-3d
