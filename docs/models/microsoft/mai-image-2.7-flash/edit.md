# MAI Image 2.7 Flash Edit API: pricing, parameters and code examples

`microsoft/mai-image-2.7-flash/edit` · image generation model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/microsoft.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.7-flash%2Fedit#inspect)

**Price:** $0.0129 per run in this example (actual price may vary) · **Modes:** async

MAI Image 2.7 Flash Edit by Microsoft edits images from a text instruction, combining up to five reference images.

## Pricing

- Depends on parameters (`params.images`).

| parameters | USD |
|---|---|
| defaults | 0.0129 |

Formula: `0.0103 + 0.0026 * float(len(params.images ?? []))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-image-2.7-flash%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-image-2.7-flash%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-image-2.7-flash/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/a3bf1d82-c235-4fa8-a0fc-61723ec5b8e2/input/63eb5a61-7940-4761-a2c4-4beb137844b9.png"], "prompt": "Place this figure on a wooden desk next to a cup of coffee, soft morning light."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/mai-image-2.7-flash/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/a3bf1d82-c235-4fa8-a0fc-61723ec5b8e2/input/63eb5a61-7940-4761-a2c4-4beb137844b9.png'], 'prompt': 'Place this figure on a wooden desk next to a cup of coffee, soft morning light.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("microsoft/mai-image-2.7-flash/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/a3bf1d82-c235-4fa8-a0fc-61723ec5b8e2/input/63eb5a61-7940-4761-a2c4-4beb137844b9.png"
  ],
  "prompt": "Place this figure on a wooden desk next to a cup of coffee, soft morning light."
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
	result, err := c.Run(ctx, "microsoft/mai-image-2.7-flash/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"images": []any{"https://static.sandbase.ai/examples/a3bf1d82-c235-4fa8-a0fc-61723ec5b8e2/input/63eb5a61-7940-4761-a2c4-4beb137844b9.png"},
		"prompt": "Place this figure on a wooden desk next to a cup of coffee, soft morning light.",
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
| `images` | array | yes | Images to edit or use as references, 1 to 5 files or URLs.  |
| `prompt` | string | yes | Instruction describing the edit.  |
| `background` | string |  | transparent returns an alpha channel (png or webp output). one of: `opaque`, `transparent`; default `"opaque"` |
| `aspect_ratio` | string |  | Output shape. Leave unset to stay close to the input image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | Image file format. one of: `png`, `jpeg`, `webp`; default `"png"` |

## Details

MAI Image 2.7 Flash Edit changes one or more input images from a text instruction. Up to five images can be combined as references.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `images` | image files or URLs, required | — | 1 to 5 images. |
| `prompt` | string, required | — | The edit to make. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Unset keeps a size close to the input. |
| `background` | `opaque` / `transparent` | `opaque` | `transparent` needs png or webp. |
| `output_format` | `png` / `jpeg` / `webp` | `png` | File format. |
### Billing
$0.0103 per output image plus $0.0026 per input image.
| Input images | Price |
|---|---|
| 1 | $0.0129 |
| 5 | $0.0233 |
Failed runs are not charged.
### Also on SandBase
Related: [`microsoft/mai-image-2.7-flash`](../mai-image-2.7-flash.md), [`microsoft/mai-image-2.5/edit`](../mai-image-2.5/edit.md).

---
Machine-readable: [`catalog/models/microsoft/mai-image-2.7-flash/edit.json`](../../../../catalog/models/microsoft/mai-image-2.7-flash/edit.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-image-2.7-flash/edit
