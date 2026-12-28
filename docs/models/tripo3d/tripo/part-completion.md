# Tripo Part Completion API: pricing, parameters and code examples

`tripo3d/tripo/part-completion` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fpart-completion#inspect)

**Price:** $0.7–$0.9 per run in these examples (actual price may fall outside this range) · **Modes:** async

Tripo Part Completion splits a 3D model into parts and rebuilds the hidden or missing surfaces of each part in one call (Tripo Segment + Complete).

## Pricing

- Depends on parameters (`params.completion_mode`).

| parameters | USD |
|---|---|
| completion_mode="ai_completion" | 0.9 |
| completion_mode="quick_cap" | 0.7 |

Formula: `0.40 + ((params.completion_mode ?? "ai_completion") == "quick_cap" ? 0.30 : 0.50)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fpart-completion#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fpart-completion#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/part-completion", "completion_mode": "quick_cap", "model_url": "https://static.sandbase.ai/examples/bc0d2ec5-37d0-4ea3-a665-d5aab6262e37/input/f6392aba-5a49-4827-bc34-abc90f875c7d.fbx", "segmentation_granularity": "simple"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/part-completion', {'completion_mode': 'quick_cap', 'model_url': 'https://static.sandbase.ai/examples/bc0d2ec5-37d0-4ea3-a665-d5aab6262e37/input/f6392aba-5a49-4827-bc34-abc90f875c7d.fbx', 'segmentation_granularity': 'simple'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/part-completion", {
  "completion_mode": "quick_cap",
  "model_url": "https://static.sandbase.ai/examples/bc0d2ec5-37d0-4ea3-a665-d5aab6262e37/input/f6392aba-5a49-4827-bc34-abc90f875c7d.fbx",
  "segmentation_granularity": "simple"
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
	result, err := c.Run(ctx, "tripo3d/tripo/part-completion", sandbase.Params{
		"completion_mode": "quick_cap",
		"model_url": "https://static.sandbase.ai/examples/bc0d2ec5-37d0-4ea3-a665-d5aab6262e37/input/f6392aba-5a49-4827-bc34-abc90f875c7d.fbx",
		"segmentation_granularity": "simple",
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
| `model_url` | string | yes | URL of the input 3D model (GLB, GLTF, FBX, OBJ or STL, up to 150 MB).  |
| `ref_image` | string |  | v2.0 only. Reference image guiding the parts.  |
| `part_names` | array |  | Only complete these parts (tripo_part_0, tripo_part_1, ...). All parts when unset.  |
| `model_version` | string |  | v2.0-20260430 splits by meaning (semantic labels plus geometry). Tripo retired v1.0-20250506 on 2026-12-01. one of: `v2.0-20260430`; default `"v2.0-20260430"` |
| `completion_mode` | string |  | ai_completion rebuilds missing geometry; quick_cap closes holes quickly and costs less. one of: `ai_completion`, `quick_cap`; default `"ai_completion"` |
| `split_by_connectivity` | boolean |  | v2.0 only. Also split disconnected pieces. default `true` |
| `segmentation_granularity` | string |  | Part granularity. Ignored when ref_image is set. one of: `simple`, `balanced`, `detailed`; default `"balanced"` |

## Details

Tripo Part Completion splits a 3D model into parts and rebuilds the hidden or missing surfaces of each part in one call (Tripo Segment + Complete).
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the input 3D model (GLB, GLTF, FBX, OBJ or STL, up to 150 MB). |
| `completion_mode` | `ai_completion` / `quick_cap` | `ai_completion` | ai_completion rebuilds missing geometry; quick_cap closes holes quickly and costs less. |
| `model_version` | `v2.0-20260430` | `v2.0-20260430` | v2.0-20260430 splits by meaning (semantic labels plus geometry). Tripo retired v1.0-20250506 on 2026-12-01. |
| `segmentation_granularity` | `simple` / `balanced` / `detailed` | `balanced` | Part granularity. Ignored when ref_image is set. |
| `split_by_connectivity` | boolean | `true` | v2.0 only. Also split disconnected pieces. |
| `ref_image` | string | — | v2.0 only. Reference image guiding the parts. |
| `part_names` | array | — | Only complete these parts (tripo_part_0, tripo_part_1, ...). All parts when unset. |
### Output
- `url`: Completed parts model (GLB).
- `segmented`: Segmented model before completion.
- `thumbnail`: Preview render.
### Billing
| completion_mode | Price |
|---|---|
| ai_completion | $0.90 ($0.40 segment + $0.50 completion) |
| quick_cap | $0.70 ($0.40 + $0.30) |
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/part-completion.json`](../../../../catalog/models/tripo3d/tripo/part-completion.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/part-completion
