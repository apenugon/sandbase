# Meshy Creative Lab Keychain API: pricing, parameters and code examples

`meshy/creative-lab/keychain` · image generation model · Meshy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meshy.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meshy%2Fcreative-lab%2Fkeychain#inspect)

**Price:** $1.44 per call · **Modes:** async

Turns a photo into a 3D-printable keychain medallion, optionally with a name on its face.

## Pricing

- **$1.44 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fcreative-lab%2Fkeychain#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meshy%2Fcreative-lab%2Fkeychain#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meshy/creative-lab/keychain", "image": "https://static.sandbase.ai/examples/001021be-9b89-4dd5-bdff-17cded73b67a/input/4b857cac-9de7-4134-b8c2-7f5d04d7ad30.jpg", "name_text": "Corgi"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meshy/creative-lab/keychain', {'image': 'https://static.sandbase.ai/examples/001021be-9b89-4dd5-bdff-17cded73b67a/input/4b857cac-9de7-4134-b8c2-7f5d04d7ad30.jpg', 'name_text': 'Corgi'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meshy/creative-lab/keychain", {
  "image": "https://static.sandbase.ai/examples/001021be-9b89-4dd5-bdff-17cded73b67a/input/4b857cac-9de7-4134-b8c2-7f5d04d7ad30.jpg",
  "name_text": "Corgi"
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
	result, err := c.Run(ctx, "meshy/creative-lab/keychain", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/001021be-9b89-4dd5-bdff-17cded73b67a/input/4b857cac-9de7-4134-b8c2-7f5d04d7ad30.jpg",
		"name_text": "Corgi",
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
| `size_mm` | number |  | Edge of the bounding square in millimeters. default `40`; range 10–400 |
| `name_text` | string |  | Name shown on the keychain, up to 10 characters.  |
| `badge_shape` | string |  | Outline used when the subject is not traced. one of: `circle`, `rounded-rect`, `hexagon`, `shield`, `star`; default `"circle"` |

## Details

Turns a photo into a 3D-printable keychain medallion, optionally with a name on its face.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Photo of the subject, as an image URL or base64 data URI (JPG, PNG or WebP). |
| `name_text` | string | — | Name shown on the keychain, up to 10 characters. |
| `badge_shape` | `circle` / `rounded-rect` / `hexagon` / `shield` / `star` | `"circle"` | Outline used when the subject is not traced. |
| `size_mm` | number 10–400 | `40` | Edge of the bounding square in millimeters. |
### Output
- `url`: Keychain GLB.
- `concept_image`: Colorized concept image.
### Billing
$1.44 per object (concept image + 3D build).

---
Machine-readable: [`catalog/models/meshy/creative-lab/keychain.json`](../../../../catalog/models/meshy/creative-lab/keychain.json) · Store page: https://www.sandbase.ai/model/meshy/creative-lab/keychain
