# Hunyuan 3D 3.6 Text to 3D API: pricing, parameters and code examples

`tencent/hunyuan-3d/3.6/text-to-3d` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.6%2Ftext-to-3d#inspect)

**Price:** $0.8–$2 per run in these examples (actual price may fall outside this range) · **Modes:** async

Hunyuan 3D 3.6 (Hy3D 3.6) is Tencent's newest native 3D generation model. Turn a text prompt into a detailed high-poly 3D model with PBR materials, up to 2,000,000 faces, for games, film and 3D printing.

## Pricing

- Depends on parameters (`params.generate_type`).

| parameters | USD |
|---|---|
| generate_type="Normal" | 2 |
| generate_type="Geometry" | 0.8 |

Formula: `((params.generate_type ?? "Normal") == "Geometry" ? 0.80 : 2.00)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.6%2Ftext-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.6%2Ftext-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.6/text-to-3d", "prompt": "A carved wooden treasure chest with brass corner guards and an iron lock"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/3.6/text-to-3d', {'prompt': 'A carved wooden treasure chest with brass corner guards and an iron lock'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/3.6/text-to-3d", {
  "prompt": "A carved wooden treasure chest with brass corner guards and an iron lock"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/3.6/text-to-3d", sandbase.Params{
		"prompt": "A carved wooden treasure chest with brass corner guards and an iron lock",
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
| `prompt` | string | yes | Text description of the 3D content to generate. Max 1024 UTF-8 characters.  |
| `enable_pbr` | boolean |  | Generate PBR materials (metallic, roughness, normal). Ignored for Geometry output. default `false` |
| `face_count` | integer |  | Target polygon face count, 40,000 to 2,000,000. range 40000–2000000 |
| `generate_type` | string |  | Normal: textured model. Geometry: geometry-only white model. one of: `Normal`, `Geometry`; default `"Normal"` |

## Details

Hunyuan 3D 3.6 (Hy3D 3.6) is Tencent's newest native 3D model, released 2026-11-27. It learns geometry, textures and materials directly from 3D assets, with cleaner surfaces, sharper hard-surface structure and higher-quality PBR textures than 3.1. It turns a text prompt into a textured or geometry-only model of up to 2,000,000 faces.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 1,024 characters. |
| `enable_pbr` | boolean | false | PBR materials. |
| `face_count` | integer 40000–2000000 | — | Target face count. |
| `generate_type` | `Normal` / `Geometry` | `Normal` | `Normal` textured or `Geometry` (untextured). |

### Billing
| Request | Price |
|---|---|
| Textured (`generate_type` = `Normal`) | $2.00 |
| Geometry only (`generate_type` = `Geometry`) | $0.80 |
PBR materials and a custom face count do not change the price. Failed runs are not charged.
### Also on SandBase
Other Hunyuan 3D endpoints: [`tencent/hunyuan-3d/3.6/image-to-3d`](image-to-3d.md), [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](../3.1/pro/text-to-3d.md).

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/3.6/text-to-3d.json`](../../../../../catalog/models/tencent/hunyuan-3d/3.6/text-to-3d.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/3.6/text-to-3d
