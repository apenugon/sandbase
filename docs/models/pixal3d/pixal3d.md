# Pixal3D API: pricing, parameters and code examples

`pixal3d/pixal3d` · image generation model · pixal3d · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pixal3d.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixal3d%2Fpixal3d#inspect)

**Price:** $0.3–$0.42 per run in these examples (actual price may fall outside this range) · **Modes:** async

Pixal3D generates a high-fidelity textured 3D model (GLB) from a single image.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution=1024 | 0.3 |
| resolution=1536 | 0.42 |

Formula: `(params.resolution ?? 1024) == 1536 ? 0.42 : 0.3`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixal3d%2Fpixal3d#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixal3d%2Fpixal3d#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixal3d/pixal3d", "image": "https://static.sandbase.ai/examples/0aae330f-ad5f-4988-8393-79047a49cd88/input/d0c53122-f929-4cd4-9073-2a48d77f2859.png"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixal3d/pixal3d', {'image': 'https://static.sandbase.ai/examples/0aae330f-ad5f-4988-8393-79047a49cd88/input/d0c53122-f929-4cd4-9073-2a48d77f2859.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixal3d/pixal3d", {
  "image": "https://static.sandbase.ai/examples/0aae330f-ad5f-4988-8393-79047a49cd88/input/d0c53122-f929-4cd4-9073-2a48d77f2859.png"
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
	result, err := c.Run(ctx, "pixal3d/pixal3d", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/0aae330f-ad5f-4988-8393-79047a49cd88/input/d0c53122-f929-4cd4-9073-2a48d77f2859.png",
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
| `seed` | integer |  | Random seed for reproducible results.  |
| `image` | string | yes | Image of the object to convert to 3D.  |
| `remesh` | boolean |  | Rebuild the mesh topology for cleaner triangles. Slower, but usually better for animation or 3D printing. default `true` |
| `resolution` | integer |  | Generation resolution. Higher is slower and more detailed, and changes the price. one of: `1024`, `1536`; default `1024` |
| `texture_size` | integer |  | Resolution of the baked texture image. Higher values keep finer surface detail but produce larger files. one of: `1024`, `2048`, `4096`; default `2048` |
| `decimation_target` | integer |  | Target number of vertices in the final mesh. Lower values give smaller files; 20k-50k suits web and mobile. default `200000`; range 5000–1586021 |

## Details

Pixal3D generates a high-fidelity textured 3D model (GLB) from a single image.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Image of the object to convert to 3D. |
| `resolution` | `1024` / `1536` | `1024` | Generation resolution. Higher is slower and more detailed, and changes the price. |
| `texture_size` | `1024` / `2048` / `4096` | `2048` | Resolution of the baked texture image. Higher values keep finer surface detail but produce larger files. |
| `decimation_target` | integer 5000–1586021 | `200000` | Target number of vertices in the final mesh. Lower values give smaller files; 20k-50k suits web and mobile. |
| `remesh` | boolean | `true` | Rebuild the mesh topology for cleaner triangles. Slower, but usually better for animation or 3D printing. |
| `seed` | integer | — | Random seed for reproducible results. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
### Billing
$0.30 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| resolution = 1024 | $0.30 |
| resolution = 1536 | $0.42 |
Failed runs are not charged.

---
Machine-readable: [`catalog/models/pixal3d/pixal3d.json`](../../../catalog/models/pixal3d/pixal3d.json) · Store page: https://www.sandbase.ai/model/pixal3d/pixal3d
