# Tripo Retarget API: pricing, parameters and code examples

`tripo3d/tripo/retarget` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fretarget#inspect)

**Price:** $0.1 per run in this example (actual price may vary) · **Modes:** async

Tripo Retarget applies preset animations to an already-rigged 3D model, such as a Tripo Rig output, without rigging it again.

## Pricing

- Depends on parameters (`params.animations`).

| parameters | USD |
|---|---|
| defaults | 0.1 |

Formula: `0.10 * Math.max(1.0, len(params.animations ?? []) * 1.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fretarget#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fretarget#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/retarget", "animation": "preset:walk", "model_url": "https://static.sandbase.ai/examples/ec353d22-8715-4031-a06f-3d1ceed5e084/input/d8515c01-7130-40d4-be19-39c185d0edfc.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/retarget', {'animation': 'preset:walk', 'model_url': 'https://static.sandbase.ai/examples/ec353d22-8715-4031-a06f-3d1ceed5e084/input/d8515c01-7130-40d4-be19-39c185d0edfc.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/retarget", {
  "animation": "preset:walk",
  "model_url": "https://static.sandbase.ai/examples/ec353d22-8715-4031-a06f-3d1ceed5e084/input/d8515c01-7130-40d4-be19-39c185d0edfc.glb"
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
	result, err := c.Run(ctx, "tripo3d/tripo/retarget", sandbase.Params{
		"animation": "preset:walk",
		"model_url": "https://static.sandbase.ai/examples/ec353d22-8715-4031-a06f-3d1ceed5e084/input/d8515c01-7130-40d4-be19-39c185d0edfc.glb",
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
| `animation` | string |  | One preset, e.g. preset:walk. The preset must match how the model was rigged. Tripo Rig v3.0 biped: preset:idle, walk, run, dive, climb, jump, slash, shoot, hurt, fall, turn. Quadruped and other rig types:…  |
| `model_url` | string | yes | File or URL of a rigged 3D model (GLB, GLTF, FBX, OBJ or STL, up to 150 MB), for example the output of Tripo Rig. The run fails if the model has no usable skeleton.  |
| `animations` | array |  | 1 to 5 presets in one file (same names as animation). Each animation is billed.  |
| `out_format` | string |  | Format of the animated model. one of: `glb`, `fbx`; default `"glb"` |
| `animate_in_place` | boolean |  | Remove root motion so the character stays in place. default `false` |
| `export_with_geometry` | boolean |  | Include the mesh in the animated file; false exports the skeleton animation only. default `true` |

## Details

Tripo Retarget applies preset animations to an already-rigged 3D model, such as a Tripo Rig output, without rigging it again.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of a rigged 3D model (GLB, GLTF, FBX, OBJ or STL, up to 150 MB), for example the output of Tripo Rig. The run fails if the model has no usable skeleton. |
| `animation` | string | — | One preset, e.g. preset:walk. The preset must match how the model was rigged. Tripo Rig v3.0 biped: preset:idle, walk, run, dive, climb, jump, slash, shoot, hurt, fall, turn. Quadruped and other rig types: preset:quadruped:walk, preset:hexapod:walk, preset:octopod:walk, preset:serpentine:march, preset:aquatic:march. Tripo Rig v1.0: preset:biped:<name>. Use animation or animations. |
| `animations` | array | — | 1 to 5 presets in one file (same names as animation). Each animation is billed. |
| `out_format` | `glb` / `fbx` | `glb` | Format of the animated model. |
| `export_with_geometry` | boolean | `true` | Include the mesh in the animated file; false exports the skeleton animation only. |
| `animate_in_place` | boolean | `false` | Remove root motion so the character stays in place. |
### Output
- `url`: Animated model.
- `thumbnail`: Preview render.
### Billing
$0.10 per animation. Failed runs are not charged.

To rig and animate an unrigged model in one call, use Tripo Animate.

---
Machine-readable: [`catalog/models/tripo3d/tripo/retarget.json`](../../../../catalog/models/tripo3d/tripo/retarget.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/retarget
