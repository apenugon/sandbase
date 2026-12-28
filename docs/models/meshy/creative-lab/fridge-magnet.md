# Meshy Creative Lab Fridge Magnet API: pricing, parameters and code examples

`meshy/creative-lab/fridge-magnet` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meshy.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fcreative-lab%2Ffridge-magnet#inspect)

**Price:** $1.44 per call · **Modes:** async

Turns a photo into a colorized relief fridge magnet ready to 3D print.

## Pricing

- **$1.44 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fcreative-lab%2Ffridge-magnet#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fcreative-lab%2Ffridge-magnet#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/creative-lab/fridge-magnet", "image": "https://static.sandbase.ai/examples/b5c313b5-8310-42c8-abae-8ef1738dd38f/input/81cb2e0d-2ab0-474a-b265-9b21bbb7d208.jpg"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/creative-lab/fridge-magnet', {'image': 'https://static.sandbase.ai/examples/b5c313b5-8310-42c8-abae-8ef1738dd38f/input/81cb2e0d-2ab0-474a-b265-9b21bbb7d208.jpg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/creative-lab/fridge-magnet", {
  "image": "https://static.sandbase.ai/examples/b5c313b5-8310-42c8-abae-8ef1738dd38f/input/81cb2e0d-2ab0-474a-b265-9b21bbb7d208.jpg"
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
	result, err := c.Run(ctx, "meshy/creative-lab/fridge-magnet", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/b5c313b5-8310-42c8-abae-8ef1738dd38f/input/81cb2e0d-2ab0-474a-b265-9b21bbb7d208.jpg",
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
| `image` | string | yes | Photo of the subject, as an image URL or base64 data URI (JPG, PNG or WebP).  |
| `size_mm` | number |  | Edge of the bounding square in millimeters. default `60`; range 10–400 |
| `badge_shape` | string |  | Outline used when the subject is not traced. one of: `circle`, `rounded-rect`, `hexagon`, `shield`, `star`; default `"rounded-rect"` |

## Details

Turns a photo into a colorized relief fridge magnet ready to 3D print.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Photo of the subject, as an image URL or base64 data URI (JPG, PNG or WebP). |
| `badge_shape` | `circle` / `rounded-rect` / `hexagon` / `shield` / `star` | `"rounded-rect"` | Outline used when the subject is not traced. |
| `size_mm` | number 10–400 | `60` | Edge of the bounding square in millimeters. |
### Output
- `url`: Magnet GLB.
- `concept_image`: Concept image.
### Billing
$1.44 per object (concept image + 3D build).

---
Machine-readable: [`catalog/models/meshy/creative-lab/fridge-magnet.json`](../../../../catalog/models/meshy/creative-lab/fridge-magnet.json) · Store page: https://www.sandbase.ai/model/meshy/creative-lab/fridge-magnet
