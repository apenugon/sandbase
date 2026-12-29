# Seedream 5.5 Edit API: pricing, parameters and code examples

`bytedance/seedream/5.5/edit` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/bytedance.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedream%2F5.5%2Fedit#inspect)

**Price:** $0.028–$0.043 per run in these examples (actual price may fall outside this range) · **Modes:** async

Seedream 5.5 Edit by ByteDance edits images with text instructions and up to 10 reference images. It keeps unedited regions stable across many rounds of editing and can return transparent-background (RGBA) PNGs.

## Pricing

- Depends on parameters (`params.images`, `params.num_images`, `params.resolution`).

| parameters | USD |
|---|---|
| num_images=1, resolution="1K" | 0.028 |
| num_images=1, resolution="1.5K" | 0.028 |
| num_images=1, resolution="2K" | 0.043 |

Formula: `(params.num_images ?? 1) * (((params.resolution ?? "2K") == "2K" ? 0.035 : 0.02) + len(params.images ?? []) * 0.008)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F5.5%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F5.5%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedream/5.5/edit", "aspect_ratio": "16:9", "background": "opaque", "images": ["https://static.sandbase.ai/examples/49b822da-45bc-4cde-8457-340038e2e462/input/ef7b2adc-6272-4a5e-807f-5cbb86b8d6e2.png"], "prompt": "Have the person blow a round, semi-transparent pink bubblegum bubble. Preserve the identity, facial features, gaze, hairstyle, pearl earrings, clothing, pose, blue background, composition, and visual style of the person."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedream/5.5/edit', {'aspect_ratio': '16:9', 'background': 'opaque', 'images': ['https://static.sandbase.ai/examples/49b822da-45bc-4cde-8457-340038e2e462/input/ef7b2adc-6272-4a5e-807f-5cbb86b8d6e2.png'], 'prompt': 'Have the person blow a round, semi-transparent pink bubblegum bubble. Preserve the identity, facial features, gaze, hairstyle, pearl earrings, clothing, pose, blue background, composition, and visual style of the person.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bytedance/seedream/5.5/edit", {
  "aspect_ratio": "16:9",
  "background": "opaque",
  "images": [
    "https://static.sandbase.ai/examples/49b822da-45bc-4cde-8457-340038e2e462/input/ef7b2adc-6272-4a5e-807f-5cbb86b8d6e2.png"
  ],
  "prompt": "Have the person blow a round, semi-transparent pink bubblegum bubble. Preserve the identity, facial features, gaze, hairstyle, pearl earrings, clothing, pose, blue background, composition, and visual style of the person."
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
	result, err := c.Run(ctx, "bytedance/seedream/5.5/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"background": "opaque",
		"images": []any{"https://static.sandbase.ai/examples/49b822da-45bc-4cde-8457-340038e2e462/input/ef7b2adc-6272-4a5e-807f-5cbb86b8d6e2.png"},
		"prompt": "Have the person blow a round, semi-transparent pink bubblegum bubble. Preserve the identity, facial features, gaze, hairstyle, pearl earrings, clothing, pose, blue background, composition, and visual style of the person.",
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
| `images` | array | yes | List of URLs of input reference images. Up to 10 images are supported; if more are sent, only the last 10 are used.  |
| `prompt` | string | yes | The text prompt used to edit the image.  |
| `background` | string |  | auto lets the model decide; transparent returns a PNG with an alpha channel (requires png output); opaque never adds transparency. one of: `auto`, `transparent`, `opaque`; default `"auto"` |
| `num_images` | integer |  | The number of edited images to generate. Currently limited to 1. default `1`; range 1–1 |
| `resolution` | string |  | Output resolution tier. 1K and 1.5K cost less; 2K is the highest quality. one of: `1K`, `1.5K`, `2K`; default `"2K"` |
| `aspect_ratio` | string |  | The aspect ratio of the edited image. Leave unset to follow the reference image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The file format of the generated image. Use png for transparent backgrounds. one of: `jpeg`, `png`; default `"png"` |

## Details

Seedream 5.5 Edit changes or combines up to 10 images with a text instruction. It keeps unedited regions stable across many rounds of editing and can return transparent-background (RGBA) PNGs.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `images` | image URL[] (≤10), required | — | Images to edit or combine, Image 1, Image 2, … |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Omit to follow the input image. |
| `resolution` | `1K` / `1.5K` / `2K` | `2K` | Output resolution tier. |
| `background` | `auto` / `transparent` / `opaque` | `auto` | `transparent` returns a PNG with an alpha channel; `opaque` keeps multi-round edits most consistent. |
| `num_images` | integer 1–1 | 1 | Fixed at 1. |
| `output_format` | `png` / `jpeg` | `png` | Use `png` for transparent backgrounds. |

### Billing

$0.035 per output image at 2K ($0.02 at 1K or 1.5K), plus $0.008 for each input image.

| Inputs | 1K / 1.5K | 2K |
|---|---|---|
| 1 input image | $0.028 | $0.043 |
| 3 input images | $0.044 | $0.059 |
| 10 input images | $0.10 | $0.115 |

Failed runs are not charged.

### Prompting

- Say which image is the base and what each other image contributes.
- State what to change and list what must stay the same.
- For multi-round editing, feed the previous output back in as the next input and change one thing per round.

### Limits

- One output image per request.
- Up to 10 input images.

### Also on SandBase

Other Seedream endpoints: [`bytedance/seedream/5.5`](../5.5.md), [`bytedance/seedream/5.0/pro`](../5.0/pro.md), [`bytedance/seedream/5.0/pro/edit`](../5.0/pro/edit.md), [`bytedance/seedream/5.0/flash`](../5.0/flash.md), [`bytedance/seedream/5.0/flash/edit`](../5.0/flash/edit.md), [`bytedance/seedream/5.0/lite/edit`](../5.0/lite/edit.md), [`bytedance/seedream/4.5/edit`](../4.5/edit.md).

---
Machine-readable: [`catalog/models/bytedance/seedream/5.5/edit.json`](../../../../../catalog/models/bytedance/seedream/5.5/edit.json) · Store page: https://www.sandbase.ai/model/bytedance/seedream/5.5/edit
