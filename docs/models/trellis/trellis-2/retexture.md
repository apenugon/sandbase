# TRELLIS.2 Retexture API: pricing, parameters and code examples

`trellis/trellis-2/retexture` · image generation model · trellis · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/trellis.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trellis%2Ftrellis-2%2Fretexture#inspect)

**Price:** $0.2–$0.24 per run in these examples (actual price may fall outside this range) · **Modes:** async

TRELLIS.2 Retexture by Microsoft paints new textures onto an existing 3D mesh (GLB, OBJ, PLY or STL) from a reference image.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution=512 | 0.2 |
| resolution=1024 | 0.24 |

Formula: `(params.resolution ?? 1024) == 512 ? 0.2 : 0.24`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trellis%2Ftrellis-2%2Fretexture#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trellis%2Ftrellis-2%2Fretexture#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trellis/trellis-2/retexture", "image": "https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/a3464a2f-4f92-4afd-9f94-8cdf0059b338.png", "model_url": "https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/caff59c3-5264-4305-bc2b-63d1b53bb3ad.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trellis/trellis-2/retexture', {'image': 'https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/a3464a2f-4f92-4afd-9f94-8cdf0059b338.png', 'model_url': 'https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/caff59c3-5264-4305-bc2b-63d1b53bb3ad.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trellis/trellis-2/retexture", {
  "image": "https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/a3464a2f-4f92-4afd-9f94-8cdf0059b338.png",
  "model_url": "https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/caff59c3-5264-4305-bc2b-63d1b53bb3ad.glb"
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
	result, err := c.Run(ctx, "trellis/trellis-2/retexture", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/a3464a2f-4f92-4afd-9f94-8cdf0059b338.png",
		"model_url": "https://static.sandbase.ai/examples/58df2e9a-50f3-4876-9093-7370da282318/input/caff59c3-5264-4305-bc2b-63d1b53bb3ad.glb",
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
| `image` | string | yes | Reference image for the new texture.  |
| `model_url` | string | yes | URL of the untextured 3D mesh to retexture. Supports GLB, OBJ, PLY and STL.  |
| `resolution` | integer |  | Internal texture generation resolution. Higher gives finer texture detail, and changes the price. one of: `512`, `1024`; default `1024` |
| `texture_size` | integer |  | Resolution of the baked texture image. Higher values keep finer surface detail but produce larger files. one of: `1024`, `2048`, `4096`; default `2048` |

## Details

TRELLIS.2 Retexture by Microsoft paints new textures onto an existing 3D mesh (GLB, OBJ, PLY or STL) from a reference image.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the untextured 3D mesh to retexture. Supports GLB, OBJ, PLY and STL. |
| `image` | image URL, required | — | Reference image for the new texture. |
| `resolution` | `512` / `1024` | `1024` | Internal texture generation resolution. Higher gives finer texture detail, and changes the price. |
| `texture_size` | `1024` / `2048` / `4096` | `2048` | Resolution of the baked texture image. Higher values keep finer surface detail but produce larger files. |
| `seed` | integer | — | Random seed for reproducible results. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
### Billing
$0.24 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| resolution = 512 | $0.20 |
| resolution = 1024 | $0.24 |
Failed runs are not charged.
### Also on SandBase
Other trellis 3D endpoints: [`trellis/trellis`](../trellis.md), [`trellis/trellis-2`](../trellis-2.md), [`trellis/trellis/multi`](../trellis/multi.md).

---
Machine-readable: [`catalog/models/trellis/trellis-2/retexture.json`](../../../../catalog/models/trellis/trellis-2/retexture.json) · Store page: https://www.sandbase.ai/model/trellis/trellis-2/retexture
