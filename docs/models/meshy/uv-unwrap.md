# Meshy UV Unwrap API: pricing, parameters and code examples

`meshy/uv-unwrap` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meshy.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fuv-unwrap#inspect)

**Price:** $0.2 per call · **Modes:** async

Meshy UV Unwrap creates a clean UV layout for an existing 3D model before texturing.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fuv-unwrap#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fuv-unwrap#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/uv-unwrap", "model_url": "https://static.sandbase.ai/examples/972f9ac7-cc4c-4437-9a83-ac90c09aa574/input/762be529-02f3-431d-857c-ec32f3115a40.glb"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/uv-unwrap', {'model_url': 'https://static.sandbase.ai/examples/972f9ac7-cc4c-4437-9a83-ac90c09aa574/input/762be529-02f3-431d-857c-ec32f3115a40.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/uv-unwrap", {
  "model_url": "https://static.sandbase.ai/examples/972f9ac7-cc4c-4437-9a83-ac90c09aa574/input/762be529-02f3-431d-857c-ec32f3115a40.glb"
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
	result, err := c.Run(ctx, "meshy/uv-unwrap", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/972f9ac7-cc4c-4437-9a83-ac90c09aa574/input/762be529-02f3-431d-857c-ec32f3115a40.glb",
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
| `model_url` | string | yes | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI.  |

## Details

Meshy UV Unwrap creates a clean UV layout for an existing 3D model before texturing.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI. |
### Output
- `url`: GLB with new UVs.
- `thumbnail`: Preview image.
### Billing
$0.20 per model. The mesh can have at most 40,000 faces.

---
Machine-readable: [`catalog/models/meshy/uv-unwrap.json`](../../../catalog/models/meshy/uv-unwrap.json) · Store page: https://www.sandbase.ai/model/meshy/uv-unwrap
