# Meshy Text to Motion API: pricing, parameters and code examples

`meshy/text-to-motion` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meshy.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Ftext-to-motion#inspect)

**Price:** $0.12–$0.4 per run in these examples (actual price may fall outside this range) · **Modes:** async

Meshy Text to Motion generates a standalone character motion clip from a text prompt, as FBX (prime) or BVH (swift).

## Pricing

- Depends on parameters (`params.motion_mode`).

| parameters | USD |
|---|---|
| motion_mode="prime" | 0.4 |
| motion_mode="swift" | 0.12 |

Formula: `(params.motion_mode ?? "prime") == "swift" ? 0.12 : 0.4`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Ftext-to-motion#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Ftext-to-motion#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/text-to-motion", "duration": 5, "motion_mode": "prime", "prompt": "A person skips rope in place with light double-foot bounces, turning the rope with the wrists, then crosses arms for one criss-cross jump and lands"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/text-to-motion', {'duration': 5, 'motion_mode': 'prime', 'prompt': 'A person skips rope in place with light double-foot bounces, turning the rope with the wrists, then crosses arms for one criss-cross jump and lands'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/text-to-motion", {
  "duration": 5,
  "motion_mode": "prime",
  "prompt": "A person skips rope in place with light double-foot bounces, turning the rope with the wrists, then crosses arms for one criss-cross jump and lands"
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
	result, err := c.Run(ctx, "meshy/text-to-motion", sandbase.Params{
		"duration": 5,
		"motion_mode": "prime",
		"prompt": "A person skips rope in place with light double-foot bounces, turning the rope with the wrists, then crosses arms for one criss-cross jump and lands",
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
| `prompt` | string | yes | Describe the motion, up to 400 characters.  |
| `duration` | number |  | Clip length in seconds, 2–10 in 0.5 s steps. default `3`; range 2–10 |
| `motion_mode` | string |  | prime: higher quality FBX clip; swift: faster BVH clip. one of: `prime`, `swift`; default `"prime"` |

## Details

Meshy Text to Motion generates a standalone character motion clip from a text prompt, as FBX (prime) or BVH (swift).
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the motion, up to 400 characters. |
| `duration` | number 2–10 | `3` | Clip length in seconds, 2–10 in 0.5 s steps. |
| `motion_mode` | `prime` / `swift` | `"prime"` | prime: higher quality FBX clip; swift: faster BVH clip. |
### Output
- `url`: Motion clip. prime returns an FBX file; swift returns BVH text content, stored with a `.bin` file name, so save it as `.bvh` before importing.
- `format`: `fbx` or `bvh`.
### Billing
$0.40 per clip (prime), $0.12 (swift).

---
Machine-readable: [`catalog/models/meshy/text-to-motion.json`](../../../catalog/models/meshy/text-to-motion.json) · Store page: https://www.sandbase.ai/model/meshy/text-to-motion
