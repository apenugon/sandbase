# Meshy Rigging Multi-Animation API: pricing, parameters and code examples

`meshy/rigging/multi-animation` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meshy.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Frigging%2Fmulti-animation#inspect)

**Price:** $0.56 per run in this example (actual price may vary) · **Modes:** async

Meshy Rigging Multi-Animation rigs an existing humanoid character model and generates up to 10 animation clips on the same rig.

## Pricing

- Depends on parameters (`params.animation_action_ids`).

| parameters | USD |
|---|---|
| defaults | 0.56 |

Formula: `0.2 + len(params.animation_action_ids ?? []) * 0.12`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Frigging%2Fmulti-animation#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Frigging%2Fmulti-animation#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/rigging/multi-animation", "animation_action_ids": [92, 4, 30], "model_url": "https://static.sandbase.ai/examples/ff903233-a04c-40c5-a624-e3b99ada4c10/input/64e4200d-f0c6-4d32-ba41-17b481908848.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/rigging/multi-animation', {'animation_action_ids': [92, 4, 30], 'model_url': 'https://static.sandbase.ai/examples/ff903233-a04c-40c5-a624-e3b99ada4c10/input/64e4200d-f0c6-4d32-ba41-17b481908848.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/rigging/multi-animation", {
  "animation_action_ids": [
    92,
    4,
    30
  ],
  "model_url": "https://static.sandbase.ai/examples/ff903233-a04c-40c5-a624-e3b99ada4c10/input/64e4200d-f0c6-4d32-ba41-17b481908848.glb"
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
	result, err := c.Run(ctx, "meshy/rigging/multi-animation", sandbase.Params{
		"animation_action_ids": []any{92, 4, 30},
		"model_url": "https://static.sandbase.ai/examples/ff903233-a04c-40c5-a624-e3b99ada4c10/input/64e4200d-f0c6-4d32-ba41-17b481908848.glb",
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
| `model_url` | string | yes | URL of a humanoid character model in GLB format with clearly defined limbs. Works with models from Meshy, Hunyuan, Trellis or any other 3D tool.  |
| `height_meters` | number |  | Approximate height of the character in meters. default `1.7` |
| `animation_type` | string |  | biped for humanoid characters, quadruped for four-legged animals. skeleton_template and include_fingers apply to biped only. one of: `biped`, `quadruped`; default `"biped"` |
| `include_fingers` | boolean |  | Rig the character's fingers. default `false` |
| `skeleton_template` | string |  | Skeleton template for the rig (e.g. mixamo, ue5_mannequin, unity_humanoid). Some models can only be rigged on meshyrig without fingers. one of: `mixamo`, `ue5_mannequin`, `unity_humanoid`, `maya_human_ik`, `blender_rigify_basic_human`, `max_biped`, `cc5_hd_neutral_base`, `daz_genesis9`, `meshyrig`; default `"meshyrig"` |
| `animation_action_ids` | array | yes | 1 to 10 animation preset IDs from Meshy's animation library (0 is Idle). One clip is generated per ID, in request order; duplicates are merged.  |

## Details

Meshy Rigging Multi-Animation rigs an existing humanoid character model and generates up to 10 animation clips on the same rig.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of a humanoid character model in GLB format with clearly defined limbs. Works with models from Meshy, Hunyuan, Trellis or any other 3D tool. |
| `animation_action_ids` | array (1–10), required | — | 1 to 10 animation preset IDs from Meshy's animation library (0 is Idle). One clip is generated per ID, in request order; duplicates are merged. |
| `skeleton_template` | `mixamo` / `ue5_mannequin` / `unity_humanoid` / `maya_human_ik` / `blender_rigify_basic_human` / `max_biped` / `cc5_hd_neutral_base` / `daz_genesis9` / `meshyrig` | `meshyrig` | Skeleton template for the rig (e.g. mixamo, ue5_mannequin, unity_humanoid). Some models can only be rigged on meshyrig without fingers. |
| `include_fingers` | boolean | `false` | Rig the character's fingers. |
| `height_meters` | number | `1.7` | Approximate height of the character in meters. |
| `animation_type` | `biped` / `quadruped` | `"biped"` | biped for humanoid characters, quadruped for four-legged animals. skeleton_template and include_fingers apply to biped only. |
### Output
One output item per requested animation, in request order:
- `url`: the animated character for that clip (GLB).
- `animation_fbx`: the same clip as FBX.
- `action_id`: the animation preset ID of the clip.
- `rigged_glb` / `fbx`: the rigged character without animation (same on every item).
### Billing
$0.32 per request with default settings. Price by option (other settings at default):
| Option | Price |
|---|---|
| 1 animation action ids | $0.32 |
| 2 animation action ids | $0.44 |
| 4 animation action ids | $0.68 |
Failed runs are not charged.
### Also on SandBase
Other Meshy 3D endpoints: [`meshy/6.0-lite/retexture`](../6.0-lite/retexture.md), [`meshy/6.0/retexture`](../6.0/retexture.md), [`meshy/7.0/image-to-3d`](../7.0/image-to-3d.md), [`meshy/7.0/multi-image-to-3d`](../7.0/multi-image-to-3d.md).

---
Machine-readable: [`catalog/models/meshy/rigging/multi-animation.json`](../../../../catalog/models/meshy/rigging/multi-animation.json) · Store page: https://www.sandbase.ai/model/meshy/rigging/multi-animation
