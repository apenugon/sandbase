# Hunyuan 3D Motion API: pricing, parameters and code examples

`tencent/hunyuan-3d/motion` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tencent.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fmotion#inspect)

**Price:** $0.2 per call · **Modes:** async

Hunyuan 3D Motion by Tencent generates a 3D human animation from a text prompt and returns it as an FBX on a built-in humanoid rig, 1 to 12 seconds long.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Fmotion#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Fmotion#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/motion", "duration": 4, "prompt": "A person walks forward, then waves with the right hand"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/motion', {'duration': 4, 'prompt': 'A person walks forward, then waves with the right hand'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/motion", {
  "duration": 4,
  "prompt": "A person walks forward, then waves with the right hand"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/motion", sandbase.Params{
		"duration": 4,
		"prompt": "A person walks forward, then waves with the right hand",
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
| `prompt` | string | yes | Motion description, up to 128 characters.  |
| `duration` | integer |  | Length of the motion in seconds, 1 to 12. default `5`; range 1–12 |
| `enable_mesh` | boolean |  | Include the skinned character mesh in the FBX; false returns the skeleton animation only. default `true` |
| `enable_rewrite` | boolean |  | Expand the prompt before generating. default `false` |
| `enable_duration_est` | boolean |  | Let the model choose a duration that fits the prompt. default `false` |

## Details

Hunyuan 3D Motion by Tencent generates a 3D human animation from a text prompt and returns it as an FBX on a built-in humanoid rig, 1 to 12 seconds long.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Motion description, up to 128 characters. |
| `duration` | integer 1-12 | `5` | Length of the motion in seconds, 1 to 12. |
| `enable_duration_est` | boolean | `false` | Let the model choose a duration that fits the prompt. |
| `enable_rewrite` | boolean | `false` | Expand the prompt before generating. |
| `enable_mesh` | boolean | `true` | Include the skinned character mesh in the FBX; false returns the skeleton animation only. |
### Output
- `url`: Animated FBX.
### Billing
$0.20 per run (10 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/motion.json`](../../../../catalog/models/tencent/hunyuan-3d/motion.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/motion
