# SAM 3 3D Align API: pricing, parameters and code examples

`meta/sam-3/3d-align` · image generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meta.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meta%2Fsam-3%2F3d-align#inspect)

**Price:** $0.024 per call · **Modes:** async

SAM 3D Align by Meta places a SAM 3D Body mesh into the scene of its source image, optionally combining it with a SAM 3D Objects mesh into one GLB scene.

## Pricing

- **$0.024 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fsam-3%2F3d-align#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fsam-3%2F3d-align#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/sam-3/3d-align", "image": "https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/d75579d7-0e3d-4953-8cfc-376af911dad8.png", "model_url": "https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/cafb7efd-4dda-4b32-ae69-1554d81c1878.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/sam-3/3d-align', {'image': 'https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/d75579d7-0e3d-4953-8cfc-376af911dad8.png', 'model_url': 'https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/cafb7efd-4dda-4b32-ae69-1554d81c1878.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meta/sam-3/3d-align", {
  "image": "https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/d75579d7-0e3d-4953-8cfc-376af911dad8.png",
  "model_url": "https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/cafb7efd-4dda-4b32-ae69-1554d81c1878.glb"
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
	result, err := c.Run(ctx, "meta/sam-3/3d-align", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/d75579d7-0e3d-4953-8cfc-376af911dad8.png",
		"model_url": "https://static.sandbase.ai/examples/3bf6e022-6d29-4df3-8083-6b103a64d0cc/input/cafb7efd-4dda-4b32-ae69-1554d81c1878.glb",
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
| `mask` | string |  | Optional human mask image. The full image is used when omitted.  |
| `image` | string | yes | Original image the body mesh was reconstructed from.  |
| `model_url` | string | yes | URL of the SAM 3D Body mesh (.ply or .glb) to align.  |
| `focal_length` | number |  | Focal length from SAM 3D Body metadata. Estimated from the image when omitted.  |
| `object_model_url` | string |  | Optional URL of a SAM 3D Objects mesh (.glb). When set, the output is a combined body + object scene.  |

## Details

SAM 3D Align by Meta places a SAM 3D Body mesh into the scene of its source image, optionally combining it with a SAM 3D Objects mesh into one GLB scene.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Original image the body mesh was reconstructed from. |
| `model_url` | string, required | — | URL of the SAM 3D Body mesh (.ply or .glb) to align. |
| `mask` | image URL | — | Optional human mask image. The full image is used when omitted. |
| `object_model_url` | string | — | Optional URL of a SAM 3D Objects mesh (.glb). When set, the output is a combined body + object scene. |
| `focal_length` | number | — | Focal length from SAM 3D Body metadata. Estimated from the image when omitted. |
### Output
- `url`: Main 3D file (GLB unless another export format is selected).
- `thumbnail`: Preview image rendered by the provider.
### Billing
$0.024 per request.
Failed runs are not charged.
### Also on SandBase
Other Meta 3D endpoints: [`meta/sam-3/3d-body`](3d-body.md), [`meta/sam-3/3d-objects`](3d-objects.md).

---
Machine-readable: [`catalog/models/meta/sam-3/3d-align.json`](../../../../catalog/models/meta/sam-3/3d-align.json) · Store page: https://www.sandbase.ai/model/meta/sam-3/3d-align
