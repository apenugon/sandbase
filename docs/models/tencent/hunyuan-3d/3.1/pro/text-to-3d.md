# Hunyuan 3D 3.1 Pro Text to 3D API: pricing, parameters and code examples

`tencent/hunyuan-3d/3.1/pro/text-to-3d` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpro%2Ftext-to-3d#inspect)

**Price:** $0.5–$0.8 per run in these examples (actual price may fall outside this range) · **Modes:** async

Hunyuan 3d 3.1 Pro is Tencent's text-to-3D AI model. Turn written descriptions into textured 3D objects with realistic geometry and materials.

## Pricing

- Depends on parameters (`params.enable_pbr`, `params.face_count`, `params.generate_type`).

| parameters | USD |
|---|---|
| enable_pbr=false, face_count=40000, generate_type="Normal" | 0.6 |
| enable_pbr=false, face_count=40000, generate_type="Geometry" | 0.5 |
| enable_pbr=false, face_count=1500000, generate_type="Normal" | 0.6 |
| enable_pbr=false, face_count=1500000, generate_type="Geometry" | 0.5 |
| enable_pbr=true, face_count=40000, generate_type="Normal" | 0.8 |
| enable_pbr=true, face_count=40000, generate_type="Geometry" | 0.5 |
| enable_pbr=true, face_count=1500000, generate_type="Normal" | 0.8 |
| enable_pbr=true, face_count=1500000, generate_type="Geometry" | 0.5 |

Formula: `((params.generate_type ?? "Normal") == "Geometry" ? 0.30 : 0.40) + ((params.enable_pbr ?? false) && (params.generate_type ?? "Normal") != "Geometry" ? 0.20 : 0.0) + ((params.face_count ?? 0) > 0 ? 0.20 : 0.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpro%2Ftext-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpro%2Ftext-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.1/pro/text-to-3d", "prompt": "A vintage brass diving helmet with round glass portholes and riveted seams"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/3.1/pro/text-to-3d', {'prompt': 'A vintage brass diving helmet with round glass portholes and riveted seams'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/3.1/pro/text-to-3d", {
  "prompt": "A vintage brass diving helmet with round glass portholes and riveted seams"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/3.1/pro/text-to-3d", sandbase.Params{
		"prompt": "A vintage brass diving helmet with round glass portholes and riveted seams",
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
| `face_count` | integer |  | Target polygon face count (custom face count is billed as an add-on). range 40000–1500000 |
| `generate_type` | string |  | Normal: textured model. Geometry: geometry-only white model. one of: `Normal`, `Geometry`; default `"Normal"` |

## Details

Hunyuan 3D 3.1 Pro turns a text prompt into a high-detail textured or geometry-only 3D model.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 1,024 characters. |
| `enable_pbr` | boolean | false | PBR materials. |
| `face_count` | integer 40000–1500000 | — | Target face count. |
| `generate_type` | `Normal` / `Geometry` | `Normal` | `Normal` textured, `LowPoly`, or `Geometry` (untextured). |

### Billing
Tencent list price: $0.40 per textured model, $0.30 for geometry only (`generate_type: Geometry`). PBR, a custom face count each add $0.20.

| Option | Price |
|---|---|
| Default | $0.40 |
| Geometry only | $0.30 |
| With PBR | $0.60 |
| With custom face count | $0.60 |
Failed runs are not charged.

### Also on SandBase

Other Hunyuan 3D endpoints: [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](image-to-3d.md), [`tencent/hunyuan-3d/3.0/image-to-3d`](../../3.0/image-to-3d.md).

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/3.1/pro/text-to-3d.json`](../../../../../../catalog/models/tencent/hunyuan-3d/3.1/pro/text-to-3d.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/3.1/pro/text-to-3d
