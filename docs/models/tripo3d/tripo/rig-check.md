# Tripo Rig Check API: pricing, parameters and code examples

`tripo3d/tripo/rig-check` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Frig-check#inspect)

**Price:** free · **Modes:** async

Tripo Rig Check tells whether a 3D model can be auto-rigged and which skeleton type fits it. Free.

## Pricing

- **Free**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Frig-check#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Frig-check#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/rig-check", "model_url": "https://static.sandbase.ai/examples/a3bc35ce-9c14-4aee-9681-259defc1d8cb/input/e2ff0fa6-2dc2-497b-96a6-8f9be6f2f66e.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/rig-check', {'model_url': 'https://static.sandbase.ai/examples/a3bc35ce-9c14-4aee-9681-259defc1d8cb/input/e2ff0fa6-2dc2-497b-96a6-8f9be6f2f66e.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/rig-check", {
  "model_url": "https://static.sandbase.ai/examples/a3bc35ce-9c14-4aee-9681-259defc1d8cb/input/e2ff0fa6-2dc2-497b-96a6-8f9be6f2f66e.glb"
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
	result, err := c.Run(ctx, "tripo3d/tripo/rig-check", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/a3bc35ce-9c14-4aee-9681-259defc1d8cb/input/e2ff0fa6-2dc2-497b-96a6-8f9be6f2f66e.glb",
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
| `model_url` | string | yes | URL of the 3D model (GLB, FBX, OBJ or STL, up to 150 MB).  |

## Details

Tripo Rig Check tells whether a 3D model can be auto-rigged and which skeleton type fits it. Free.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, FBX, OBJ or STL, up to 150 MB). |
### Output
- `riggable`: true when the model can be rigged.
- `rig_type`: biped, quadruped, hexapod, octopod, avian, serpentine, aquatic or others.
### Billing
Free.
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/rig-check.json`](../../../../catalog/models/tripo3d/tripo/rig-check.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/rig-check
