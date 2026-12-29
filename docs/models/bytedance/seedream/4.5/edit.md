# Seedream 4.5 Edit API: pricing, parameters and code examples

`bytedance/seedream/4.5/edit` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/bytedance.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedream%2F4.5%2Fedit#inspect)

**Price:** $0.04 per call · **Modes:** async

A new-generation image creation model from ByteDance, Seedream 4.5 integrates text-to-image generation and image editing into a single unified architecture, delivering high-fidelity visuals, precise prompt control, and seamless creative workflows for professional AIGC applications.

## Pricing

- **$0.04 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F4.5%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F4.5%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedream/4.5/edit", "aspect_ratio": "9:16", "images": ["https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/dab9f55d-8321-45c2-949b-22b775898219.jpg", "https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/9990122d-8c5f-4c85-a77a-515893fa5704.jpg"], "prompt": "Print the blue and white tile pattern from image 2 across the top of the skateboard deck in image 1, keep the wood grain on the edges, studio product shot"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedream/4.5/edit', {'aspect_ratio': '9:16', 'images': ['https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/dab9f55d-8321-45c2-949b-22b775898219.jpg', 'https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/9990122d-8c5f-4c85-a77a-515893fa5704.jpg'], 'prompt': 'Print the blue and white tile pattern from image 2 across the top of the skateboard deck in image 1, keep the wood grain on the edges, studio product shot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bytedance/seedream/4.5/edit", {
  "aspect_ratio": "9:16",
  "images": [
    "https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/dab9f55d-8321-45c2-949b-22b775898219.jpg",
    "https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/9990122d-8c5f-4c85-a77a-515893fa5704.jpg"
  ],
  "prompt": "Print the blue and white tile pattern from image 2 across the top of the skateboard deck in image 1, keep the wood grain on the edges, studio product shot"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bytedance/seedream/4.5/edit", sandbase.Params{
		"aspect_ratio": "9:16",
		"images": []any{"https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/dab9f55d-8321-45c2-949b-22b775898219.jpg", "https://static.sandbase.ai/examples/8f425cbf-d36a-4f0b-9324-0173a69a6ed2/input/9990122d-8c5f-4c85-a77a-515893fa5704.jpg"},
		"prompt": "Print the blue and white tile pattern from image 2 across the top of the skateboard deck in image 1, keep the wood grain on the edges, studio product shot",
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
| `images` | array | yes | The URLs of the images to use for image-to-image generation or image editing.  |
| `prompt` | string | yes | The text prompt to generate an image from. default `"Replace the clothing in image 1 with the outfit from image 2."` |
| `image_size` | object |  | Custom Size  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `1:1`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |

## Details

Seedream 4.5 edit: instruction-based edits and multi-image composition with consistent identity and typography.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `images` | image URL[], required | — | Images to edit or combine, Image 1, Image 2, … |
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `1:1` / `3:4` / `2:3` / `9:16` | — | Omit to follow the first input image. |
| `image_size` | object | — | Optional explicit output size; overrides `aspect_ratio`. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |

### Billing

$0.04 per output image.

| Request | Price |
|---|---|
| One image | $0.04 |

Failed runs are not charged.

### Prompting

- Say which image is the base and what each other image contributes.
- List what must not change.

### Limits

- One output image per request.

### Also on SandBase

Other Seedream endpoints: [`bytedance/seedream/5.0/pro`](../5.0/pro.md), [`bytedance/seedream/5.0/pro/edit`](../5.0/pro/edit.md), [`bytedance/seedream/5.0/lite`](../5.0/lite.md), [`bytedance/seedream/5.0/lite/edit`](../5.0/lite/edit.md), [`bytedance/seedream/5.0/flash`](../5.0/flash.md), [`bytedance/seedream/5.0/flash/edit`](../5.0/flash/edit.md), [`bytedance/seedream/4.5`](../4.5.md).

---
Machine-readable: [`catalog/models/bytedance/seedream/4.5/edit.json`](../../../../../catalog/models/bytedance/seedream/4.5/edit.json) · Store page: https://www.sandbase.ai/model/bytedance/seedream/4.5/edit
