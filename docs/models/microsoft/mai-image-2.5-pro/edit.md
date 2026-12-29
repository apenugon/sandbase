# MAI Image 2.5 Pro Edit API: pricing, parameters and code examples

`microsoft/mai-image-2.5-pro/edit` · image generation model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/microsoft.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.5-pro%2Fedit#inspect)

**Price:** $0.29 per run · **Modes:** async

Mai Image 2.5 Pro Edit by Microsoft - AI-powered image editing, style transfer, and transformation. Edit photos with natural language instructions, remove backgrounds, change styles, and enhance images effortlessly.

## Pricing

- **$0.29 per run** (USD)
- Formula: `0.29`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-image-2.5-pro%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-image-2.5-pro%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-image-2.5-pro/edit", "prompt": "Turn this into a clean, futuristic product shot with soft studio lighting.", "image": "https://storage.googleapis.com/falserverless/example_inputs/nano-banana-edit-input.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/mai-image-2.5-pro/edit', {'prompt': 'Turn this into a clean, futuristic product shot with soft studio lighting.', 'image': 'https://storage.googleapis.com/falserverless/example_inputs/nano-banana-edit-input.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("microsoft/mai-image-2.5-pro/edit", {
  "prompt": "Turn this into a clean, futuristic product shot with soft studio lighting.",
  "image": "https://storage.googleapis.com/falserverless/example_inputs/nano-banana-edit-input.png"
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
	result, err := c.Run(ctx, "microsoft/mai-image-2.5-pro/edit", sandbase.Params{
		"prompt": "Turn this into a clean, futuristic product shot with soft studio lighting.",
		"image": "https://storage.googleapis.com/falserverless/example_inputs/nano-banana-edit-input.png",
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
| `image` | string | yes | The URL of the image to edit. Provide one http(s) or data: URL. default `""` |
| `prompt` | string | yes | The instruction describing how to edit the input image(s).  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |

## Details

MAI Image 2.5 Pro edit: Microsoft's top image model for photoreal edits from an instruction.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `image` | image URL, required | — | Image to edit. JPEG, PNG, or WebP URL. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |

### Billing

$0.29 per output image.

| Request | Price |
|---|---|
| One image | $0.29 |

Failed runs are not charged.

### Prompting

- State the change and what must stay.

### Also on SandBase

Related: [`microsoft/mai-image-2.5/edit`](../mai-image-2.5/edit.md).

---
Machine-readable: [`catalog/models/microsoft/mai-image-2.5-pro/edit.json`](../../../../catalog/models/microsoft/mai-image-2.5-pro/edit.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-image-2.5-pro/edit
