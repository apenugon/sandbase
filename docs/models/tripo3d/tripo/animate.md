# Tripo Animate API: pricing, parameters and code examples

`tripo3d/tripo/animate` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fanimate#inspect)

**Price:** $0.35 per run in this example (actual price may vary) · **Modes:** async

Tripo Animate rigs a 3D character or creature and applies preset animations to it in one call (Tripo Rig + Animation Retarget).

## Pricing

- Depends on parameters (`params.animations`).

| parameters | USD |
|---|---|
| defaults | 0.35 |

Formula: `0.25 + 0.10 * Math.max(1.0, len(params.animations ?? []) * 1.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fanimate#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fanimate#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/animate", "animation": "preset:walk", "model_url": "https://static.sandbase.ai/examples/246f18f0-b4e0-47a3-b08c-046c946608a1/input/86517497-d167-4990-b5cc-5cefdd4b6365.glb", "model_version": "v3.0-20260909", "rig_type": "biped"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/animate', {'animation': 'preset:walk', 'model_url': 'https://static.sandbase.ai/examples/246f18f0-b4e0-47a3-b08c-046c946608a1/input/86517497-d167-4990-b5cc-5cefdd4b6365.glb', 'model_version': 'v3.0-20260909', 'rig_type': 'biped'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/animate", {
  "animation": "preset:walk",
  "model_url": "https://static.sandbase.ai/examples/246f18f0-b4e0-47a3-b08c-046c946608a1/input/86517497-d167-4990-b5cc-5cefdd4b6365.glb",
  "model_version": "v3.0-20260909",
  "rig_type": "biped"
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
	result, err := c.Run(ctx, "tripo3d/tripo/animate", sandbase.Params{
		"animation": "preset:walk",
		"model_url": "https://static.sandbase.ai/examples/246f18f0-b4e0-47a3-b08c-046c946608a1/input/86517497-d167-4990-b5cc-5cefdd4b6365.glb",
		"model_version": "v3.0-20260909",
		"rig_type": "biped",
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
| `spec` | string |  | Bone naming for biped rigs. actorcore, unity, unreal and vrm need rig model v3.0-20260909. one of: `tripo`, `mixamo`, `actorcore`, `unity`, `unreal`, `vrm`; default `"tripo"` |
| `rig_type` | string |  | Skeleton type. Use Tripo Rig Check to find it. one of: `biped`, `quadruped`, `hexapod`, `octopod`, `avian`, `serpentine`, `aquatic`, `others`; default `"biped"` |
| `animation` | string |  | One preset, e.g. preset:walk. Rig v3.0 biped: preset:idle, walk, run, dive, climb, jump, slash, shoot, hurt, fall, turn. Non-biped: preset:quadruped:walk, preset:hexapod:walk, preset:octopod:walk,…  |
| `model_url` | string | yes | URL of the 3D model (GLB, FBX, OBJ or STL, up to 150 MB).  |
| `animations` | array |  | 1 to 5 presets in one file (same names as animation). Each animation is billed.  |
| `out_format` | string |  | Format of the rigged and the animated model. one of: `glb`, `fbx`; default `"glb"` |
| `model_version` | string |  | v3.0-20260909 is recommended for humanoids and supports others; v2.5-20260210 for non-humanoids; v1.0-20240301 biped only (90+ presets). one of: `v3.0-20260909`, `v2.5-20260210`, `v1.0-20240301`; default `"v3.0-20260909"` |
| `animate_in_place` | boolean |  | Remove root motion so the character stays in place. default `false` |
| `export_with_geometry` | boolean |  | Include the mesh in the animated file; false exports the skeleton animation only. default `true` |

## Details

Tripo Animate rigs a 3D character or creature and applies preset animations to it in one call (Tripo Rig + Animation Retarget).
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, FBX, OBJ or STL, up to 150 MB). |
| `animation` | string | — | One preset, e.g. preset:walk. Rig v3.0 biped: preset:idle, walk, run, dive, climb, jump, slash, shoot, hurt, fall, turn. Non-biped: preset:quadruped:walk, preset:hexapod:walk, preset:octopod:walk, preset:serpentine:march, preset:aquatic:march. Rig v1.0: preset:biped:<name>. Use animation or animations. |
| `animations` | array | — | 1 to 5 presets in one file (same names as animation). Each animation is billed. |
| `model_version` | `v3.0-20260909` / `v2.5-20260210` / `v1.0-20240301` | `v3.0-20260909` | v3.0-20260909 is recommended for humanoids and supports others; v2.5-20260210 for non-humanoids; v1.0-20240301 biped only (90+ presets). |
| `rig_type` | `biped` / `quadruped` / `hexapod` / `octopod` / `avian` / `serpentine` / `aquatic` / `others` | `biped` | Skeleton type. Use Tripo Rig Check to find it. |
| `spec` | `tripo` / `mixamo` / `actorcore` / `unity` / `unreal` / `vrm` | `tripo` | Bone naming for biped rigs. actorcore, unity, unreal and vrm need rig model v3.0-20260909. |
| `out_format` | `glb` / `fbx` | `glb` | Format of the rigged and the animated model. |
| `export_with_geometry` | boolean | `true` | Include the mesh in the animated file; false exports the skeleton animation only. |
| `animate_in_place` | boolean | `false` | Remove root motion so the character stays in place. |
### Output
- `url`: Animated model.
- `rigged`: Rigged model without animation.
- `thumbnail`: Preview render.
### Billing
$0.25 for rigging plus $0.10 per animation ($0.35 with one animation).
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/animate.json`](../../../../catalog/models/tripo3d/tripo/animate.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/animate
