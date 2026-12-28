# Hunyuan 3D Rigging API: pricing, parameters and code examples

`tencent/hunyuan-3d/rigging` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tencent.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Frigging#inspect)

**Price:** $0.2 per call · **Modes:** async

Hunyuan 3D Rigging by Tencent adds a skeleton and skin weights to a human or animal model and returns a rigged FBX, optionally with a preset humanoid animation.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Frigging#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Frigging#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/rigging", "model_url": "https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/rigging', {'model_url': 'https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/rigging", {
  "model_url": "https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/rigging", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/9262c380-6d64-404c-8c69-0b34e48fcf72/input/1f8ee955-be1e-45b9-ae79-00a9a2ca19d4.glb",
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
| `model_url` | string | yes | File or URL of the model to rig (FBX or GLB, up to 60 MB). Humanoids should stand in an A-pose or T-pose without mounts, wings or loose clothing; animals should be a single biped, quadruped or bird in a simple pose.  |
| `motion_type` | integer |  | Optional preset animation for humanoids, 1 to 48 (for example 23-25 walk, 26-27 idle, 32-33 jog, 34 run, 21 backflip, 28 hip-hop dance). Not supported for animals. range 1–48 |

## Details

Hunyuan 3D Rigging by Tencent adds a skeleton and skin weights to a human or animal model and returns a rigged FBX, optionally with a preset humanoid animation.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the model to rig (FBX or GLB, up to 60 MB). Humanoids should stand in an A-pose or T-pose without mounts, wings or loose clothing; animals should be a single biped, quadruped or bird in a simple pose. |
| `motion_type` | integer 1-48 | — | Optional preset animation for humanoids, 1 to 48 (for example 23-25 walk, 26-27 idle, 32-33 jog, 34 run, 21 backflip, 28 hip-hop dance). Not supported for animals. |
### Output
- `url`: Rigged model (FBX).
### Billing
$0.20 per run (10 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/rigging.json`](../../../../catalog/models/tencent/hunyuan-3d/rigging.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/rigging
