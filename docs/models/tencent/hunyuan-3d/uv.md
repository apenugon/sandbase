# Hunyuan 3D UV API: pricing, parameters and code examples

`tencent/hunyuan-3d/uv` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tencent.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2Fuv#inspect)

**Price:** $0.2 per call · **Modes:** async

Hunyuan 3D UV by Tencent unwraps an existing FBX, OBJ or GLB model into a clean UV layout with well-placed seams.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Fuv#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2Fuv#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/uv", "model_url": "https://static.sandbase.ai/examples/7d90a69f-8140-43c2-b69f-950c6dcf916e/input/2e0d526e-7890-40be-8469-f0b0f591f05d.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/uv', {'model_url': 'https://static.sandbase.ai/examples/7d90a69f-8140-43c2-b69f-950c6dcf916e/input/2e0d526e-7890-40be-8469-f0b0f591f05d.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/uv", {
  "model_url": "https://static.sandbase.ai/examples/7d90a69f-8140-43c2-b69f-950c6dcf916e/input/2e0d526e-7890-40be-8469-f0b0f591f05d.glb"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/uv", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/7d90a69f-8140-43c2-b69f-950c6dcf916e/input/2e0d526e-7890-40be-8469-f0b0f591f05d.glb",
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
| `model_url` | string | yes | File or URL of the 3D model to unwrap (FBX, OBJ or GLB, up to 60 MB, about 30,000 faces and at most 100 parts).  |

## Details

Hunyuan 3D UV by Tencent unwraps an existing FBX, OBJ or GLB model into a clean UV layout with well-placed seams.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the 3D model to unwrap (FBX, OBJ or GLB, up to 60 MB, about 30,000 faces and at most 100 parts). |
### Output
- `url`: UV-unwrapped model (OBJ and FBX) and a preview image.
### Billing
$0.20 per run (10 Tencent Hy3D credits). Failed runs are not charged.

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/uv.json`](../../../../catalog/models/tencent/hunyuan-3d/uv.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/uv
