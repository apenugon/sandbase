# Meshy Multi-Color Print API: pricing, parameters and code examples

`meshy/print/multi-color` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meshy.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fprint%2Fmulti-color#inspect)

**Price:** $0.4 per call · **Modes:** async

Meshy Multi-Color Print turns a textured 3D model into color regions and returns a 3MF ready for a multi-color slicer.

## Pricing

- **$0.4 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fprint%2Fmulti-color#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fprint%2Fmulti-color#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/print/multi-color", "max_colors": 5, "model_url": "https://static.sandbase.ai/examples/d096eff5-05e2-41c0-8d9d-23fbebd14f12/input/92fd0213-e2b7-491e-815d-2a39406fa52c.glb", "printer_brand": "bambu", "style": "cartoon"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/print/multi-color', {'max_colors': 5, 'model_url': 'https://static.sandbase.ai/examples/d096eff5-05e2-41c0-8d9d-23fbebd14f12/input/92fd0213-e2b7-491e-815d-2a39406fa52c.glb', 'printer_brand': 'bambu', 'style': 'cartoon'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/print/multi-color", {
  "max_colors": 5,
  "model_url": "https://static.sandbase.ai/examples/d096eff5-05e2-41c0-8d9d-23fbebd14f12/input/92fd0213-e2b7-491e-815d-2a39406fa52c.glb",
  "printer_brand": "bambu",
  "style": "cartoon"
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
	result, err := c.Run(ctx, "meshy/print/multi-color", sandbase.Params{
		"max_colors": 5,
		"model_url": "https://static.sandbase.ai/examples/d096eff5-05e2-41c0-8d9d-23fbebd14f12/input/92fd0213-e2b7-491e-815d-2a39406fa52c.glb",
		"printer_brand": "bambu",
		"style": "cartoon",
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
| `style` | string |  | Color-region style. one of: `realistic`, `cartoon`; default `"realistic"` |
| `max_depth` | integer |  | Color detail depth (realistic style only). default `4`; range 3–6 |
| `model_url` | string | yes | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI.  |
| `max_colors` | integer |  | Maximum number of colors. default `4`; range 1–16 |
| `printer_brand` | string |  | Slicer preset written into the 3MF. one of: `bambu`, `anycubic`, `creality`, `flashforge`, `snapmaker`, `elegoo`, `prusa`, `qidi`, `ankermake`; default `"bambu"` |

## Details

Meshy Multi-Color Print turns a textured 3D model into color regions and returns a 3MF ready for a multi-color slicer.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | URL of the 3D model (GLB, GLTF, FBX, OBJ or STL) as a public URL or data URI. |
| `style` | `realistic` / `cartoon` | `"realistic"` | Color-region style. |
| `max_colors` | integer 1–16 | `4` | Maximum number of colors. |
| `max_depth` | integer 3–6 | `4` | Color detail depth (realistic style only). |
| `printer_brand` | `bambu` / `anycubic` / `creality` / `flashforge` / `snapmaker` / `elegoo` / `prusa` / `qidi` / `ankermake` | `"bambu"` | Slicer preset written into the 3MF. |
### Output
- `url`: Multi-color 3MF.
### Billing
$0.40 per model.

---
Machine-readable: [`catalog/models/meshy/print/multi-color.json`](../../../../catalog/models/meshy/print/multi-color.json) · Store page: https://www.sandbase.ai/model/meshy/print/multi-color
