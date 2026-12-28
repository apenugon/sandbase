# Meshy Remesh API: pricing, parameters and code examples

`meshy/remesh` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meshy.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fremesh#inspect)

**Price:** $0.2 per call · **Modes:** async

Meshy Remesh rebuilds an existing 3D model at a target face count, as triangles or quads.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fremesh#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fremesh#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/remesh", "model_url": "https://static.sandbase.ai/examples/ff1ca0a8-9d9c-4a8c-a33e-cf3225f226a9/input/c854bf08-e574-468e-8145-3f70fa642a01.glb", "target_polycount": 5000, "topology": "quad"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/remesh', {'model_url': 'https://static.sandbase.ai/examples/ff1ca0a8-9d9c-4a8c-a33e-cf3225f226a9/input/c854bf08-e574-468e-8145-3f70fa642a01.glb', 'target_polycount': 5000, 'topology': 'quad'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/remesh", {
  "model_url": "https://static.sandbase.ai/examples/ff1ca0a8-9d9c-4a8c-a33e-cf3225f226a9/input/c854bf08-e574-468e-8145-3f70fa642a01.glb",
  "target_polycount": 5000,
  "topology": "quad"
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
	result, err := c.Run(ctx, "meshy/remesh", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/ff1ca0a8-9d9c-4a8c-a33e-cf3225f226a9/input/c854bf08-e574-468e-8145-3f70fa642a01.glb",
		"target_polycount": 5000,
		"topology": "quad",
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
| `topology` | string |  | Output face type. one of: `triangle`, `quad`; default `"triangle"` |
| `auto_size` | boolean |  | Estimate the object's real-world size and scale the model to it. default `false` |
| `model_url` | string | yes | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI.  |
| `origin_at` | string |  | Where to place the model origin. one of: `bottom`, `center` |
| `resize_height` | number |  | Scale to this height in meters while remeshing (exclusive with resize_longest_side and auto_size). range 0– |
| `target_polycount` | integer |  | Target number of faces; the result can differ. default `30000`; range 100–300000 |
| `resize_longest_side` | number |  | Scale so the longest side is this many meters. range 0– |

## Details

Meshy Remesh rebuilds an existing 3D model at a target face count, as triangles or quads.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI. |
| `topology` | `triangle` / `quad` | `"triangle"` | Output face type. |
| `target_polycount` | integer 100–300000 | `30000` | Target number of faces; the result can differ. |
| `auto_size` | boolean | `false` | Estimate the object's real-world size and scale the model to it. |
| `origin_at` | `bottom` / `center` | — | Where to place the model origin. |
| `resize_height` | number 0– | — | Scale to this height in meters while remeshing (exclusive with resize_longest_side and auto_size). |
| `resize_longest_side` | number 0– | — | Scale so the longest side is this many meters. |
### Output
- `url`: Remeshed GLB.
- `thumbnail`: Preview image.
### Billing
$0.20 per model.

---
Machine-readable: [`catalog/models/meshy/remesh.json`](../../../catalog/models/meshy/remesh.json) · Store page: https://www.sandbase.ai/model/meshy/remesh
