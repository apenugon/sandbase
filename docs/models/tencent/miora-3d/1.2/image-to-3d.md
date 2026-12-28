# Miora 3D 1.2 Image to 3D API: pricing, parameters and code examples

`tencent/miora-3d/1.2/image-to-3d` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fmiora-3d%2F1.2%2Fimage-to-3d#inspect)

**Price:** $0.428571–$0.685714 per run in these examples (actual price may fall outside this range) · **Modes:** async

Miora 3D 1.2 by Tencent Design turns a single image into a high-quality textured or untextured 3D asset, with improved detail over the first Miora 3D release.

## Pricing

- Depends on parameters (`params.enable_pbr`, `params.face_count`, `params.generate_type`).

| parameters | USD |
|---|---|
| enable_pbr=false, face_count=3000, generate_type="Normal" | 0.514286 |
| enable_pbr=false, face_count=3000, generate_type="Geometry" | 0.428571 |
| enable_pbr=false, face_count=1500000, generate_type="Normal" | 0.514286 |
| enable_pbr=false, face_count=1500000, generate_type="Geometry" | 0.428571 |
| enable_pbr=true, face_count=3000, generate_type="Normal" | 0.685714 |
| enable_pbr=true, face_count=3000, generate_type="Geometry" | 0.428571 |
| enable_pbr=true, face_count=1500000, generate_type="Normal" | 0.685714 |
| enable_pbr=true, face_count=1500000, generate_type="Geometry" | 0.428571 |

Formula: `(((params.generate_type ?? "Normal") == "Geometry" ? 15 : 20) + ((params.enable_pbr ?? false) && (params.generate_type ?? "Normal") != "Geometry" ? 10 : 0) + ((params.face_count ?? 0) > 0 ? 10 : 0)) * 0.12 / 7`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fmiora-3d%2F1.2%2Fimage-to-3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fmiora-3d%2F1.2%2Fimage-to-3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/miora-3d/1.2/image-to-3d", "image": "https://static.sandbase.ai/examples/63b78af0-55bb-4970-a4a5-20a66d72b8ad/input/6b9311c8-0f79-49a8-8ce1-05ef876f34c5.png"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/miora-3d/1.2/image-to-3d', {'image': 'https://static.sandbase.ai/examples/63b78af0-55bb-4970-a4a5-20a66d72b8ad/input/6b9311c8-0f79-49a8-8ce1-05ef876f34c5.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/miora-3d/1.2/image-to-3d", {
  "image": "https://static.sandbase.ai/examples/63b78af0-55bb-4970-a4a5-20a66d72b8ad/input/6b9311c8-0f79-49a8-8ce1-05ef876f34c5.png"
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
	result, err := c.Run(ctx, "tencent/miora-3d/1.2/image-to-3d", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/63b78af0-55bb-4970-a4a5-20a66d72b8ad/input/6b9311c8-0f79-49a8-8ce1-05ef876f34c5.png",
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
| `image` | string | yes | Front view image URL. 128-5000 px per side, up to 10 MB, JPG/PNG/WEBP. Works best with a single object on a simple background.  |
| `enable_pbr` | boolean |  | Generate PBR materials (metallic, roughness, normal). Ignored for Geometry output. default `false` |
| `face_count` | integer |  | Target polygon face count. Uses the model default when unset. range 3000–1500000 |
| `generate_type` | string |  | Normal: textured model. Geometry: untextured white model. one of: `Normal`, `Geometry`; default `"Normal"` |

## Details

Miora 3D 1.2 by Tencent Design turns a single image into a high-quality textured or untextured 3D asset, with improved detail over the first Miora 3D release.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Front view image URL. 128-5000 px per side, up to 10 MB, JPG/PNG/WEBP. Works best with a single object on a simple background. |
| `generate_type` | string | "Normal" | Normal: textured model. Geometry: untextured white model. |
| `enable_pbr` | boolean | false | Generate PBR materials (metallic, roughness, normal). Ignored for Geometry output. |
| `face_count` | integer | — | Target polygon face count. Uses the model default when unset. |

### Billing

| Request | Price |
|---|---|
| Default | $0.3429 |
| Geometry (untextured) | $0.2571 |
| With PBR | $0.5143 |
| With custom face count | $0.5143 |

PBR, a custom face count each add to the default price. Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/miora-3d/1.2/image-to-3d.json`](../../../../../catalog/models/tencent/miora-3d/1.2/image-to-3d.json) · Store page: https://www.sandbase.ai/model/tencent/miora-3d/1.2/image-to-3d
