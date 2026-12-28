# Meshy Print Repair API: pricing, parameters and code examples

`meshy/print/repair` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meshy.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fprint%2Frepair#inspect)

**Price:** $0.4 per call · **Modes:** async

Meshy Print Repair fixes holes, non-manifold geometry and thin walls so a 3D model can be printed.

## Pricing

- **$0.4 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fprint%2Frepair#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fprint%2Frepair#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/print/repair", "model_url": "https://static.sandbase.ai/examples/b8eaa5e3-bc42-49aa-9326-f82581dfd780/input/b52c16ed-bd67-437f-9606-c936dfbd5762.glb"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/print/repair', {'model_url': 'https://static.sandbase.ai/examples/b8eaa5e3-bc42-49aa-9326-f82581dfd780/input/b52c16ed-bd67-437f-9606-c936dfbd5762.glb'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/print/repair", {
  "model_url": "https://static.sandbase.ai/examples/b8eaa5e3-bc42-49aa-9326-f82581dfd780/input/b52c16ed-bd67-437f-9606-c936dfbd5762.glb"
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
	result, err := c.Run(ctx, "meshy/print/repair", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/b8eaa5e3-bc42-49aa-9326-f82581dfd780/input/b52c16ed-bd67-437f-9606-c936dfbd5762.glb",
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
| `printer_type` | string |  | Printer that sets the minimum wall thickness. one of: `fdm`, `sla`, `full_color` |
| `intended_print_height_mm` | number |  | Planned print height in millimeters (GLB input). range 1–1000 |
| `intended_print_longest_side_mm` | number |  | Planned print size by its longest side in millimeters (exclusive with intended_print_height_mm). range 1–1000 |

## Details

Meshy Print Repair fixes holes, non-manifold geometry and thin walls so a 3D model can be printed.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI. |
| `printer_type` | `fdm` / `sla` / `full_color` | — | Printer that sets the minimum wall thickness. |
| `intended_print_height_mm` | number 1–1000 | — | Planned print height in millimeters (GLB input). |
| `intended_print_longest_side_mm` | number 1–1000 | — | Planned print size by its longest side in millimeters (exclusive with intended_print_height_mm). |
### Output
- `url`: Repaired GLB.
- `thumbnail`: Preview image.
### Billing
$0.40 per model.

---
Machine-readable: [`catalog/models/meshy/print/repair.json`](../../../../catalog/models/meshy/print/repair.json) · Store page: https://www.sandbase.ai/model/meshy/print/repair
