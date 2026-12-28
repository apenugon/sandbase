# Meshy Creative Lab Fidget Pixel API: pricing, parameters and code examples

`meshy/creative-lab/fidget-pixel` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meshy.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fcreative-lab%2Ffidget-pixel#inspect)

**Price:** $1.44 per call · **Modes:** async

Turns a photo into a multi-color pixel-art fidget board, returned as a 3MF.

## Pricing

- **$1.44 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fcreative-lab%2Ffidget-pixel#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fcreative-lab%2Ffidget-pixel#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/creative-lab/fidget-pixel", "color_count": 6, "grid_size": 16, "image": "https://static.sandbase.ai/examples/fef009e4-e591-4259-b83f-449e664c9285/input/f4ce8911-d0b0-460c-bbe6-d231ecac8b99.jpg", "shape": "hex", "type": "other"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/creative-lab/fidget-pixel', {'color_count': 6, 'grid_size': 16, 'image': 'https://static.sandbase.ai/examples/fef009e4-e591-4259-b83f-449e664c9285/input/f4ce8911-d0b0-460c-bbe6-d231ecac8b99.jpg', 'shape': 'hex', 'type': 'other'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/creative-lab/fidget-pixel", {
  "color_count": 6,
  "grid_size": 16,
  "image": "https://static.sandbase.ai/examples/fef009e4-e591-4259-b83f-449e664c9285/input/f4ce8911-d0b0-460c-bbe6-d231ecac8b99.jpg",
  "shape": "hex",
  "type": "other"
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
	result, err := c.Run(ctx, "meshy/creative-lab/fidget-pixel", sandbase.Params{
		"color_count": 6,
		"grid_size": 16,
		"image": "https://static.sandbase.ai/examples/fef009e4-e591-4259-b83f-449e664c9285/input/f4ce8911-d0b0-460c-bbe6-d231ecac8b99.jpg",
		"shape": "hex",
		"type": "other",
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
| `type` | string |  | person: chibi sprite; other: bead-art icon. one of: `person`, `other`; default `"other"` |
| `image` | string | yes | Photo of the subject, as an image URL or base64 data URI (JPG, PNG or WebP).  |
| `shape` | string |  | Footprint of each piece. one of: `square`, `hex`; default `"square"` |
| `grid_size` | integer |  | Cells per side. one of: `16`, `32`; default `32` |
| `color_count` | integer |  | Number of colors. default `8`; range 2–16 |

## Details

Turns a photo into a multi-color pixel-art fidget board, returned as a 3MF.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Photo of the subject, as an image URL or base64 data URI (JPG, PNG or WebP). |
| `type` | `person` / `other` | `"other"` | person: chibi sprite; other: bead-art icon. |
| `shape` | `square` / `hex` | `"square"` | Footprint of each piece. |
| `grid_size` | `16` / `32` | `32` | Cells per side. |
| `color_count` | integer 2–16 | `8` | Number of colors. |
### Output
- `url`: Multi-color 3MF.
- `concept_image`: Pixel-art image.
### Billing
$1.44 per object (concept image + 3D build).

---
Machine-readable: [`catalog/models/meshy/creative-lab/fidget-pixel.json`](../../../../catalog/models/meshy/creative-lab/fidget-pixel.json) · Store page: https://www.sandbase.ai/model/meshy/creative-lab/fidget-pixel
