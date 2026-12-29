# Nano Banana 3 Edit API: pricing, parameters and code examples

`google/nano-banana-3/edit` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/google.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fnano-banana-3%2Fedit#inspect)

**Price:** $0.0336–$0.3542 per run in these examples (actual price may fall outside this range) · **Modes:** async

Nano Banana 3 Edit is Google's most precise image editing model, merging multiple reference images with strong subject consistency and 1K to 8K output.

## Pricing

- Depends on parameters (`params.enable_image_search`, `params.enable_web_search`, `params.resolution`).

| parameters | USD |
|---|---|
| enable_image_search=false, enable_web_search=false, resolution="1K" | 0.0336 |
| enable_image_search=false, enable_web_search=false, resolution="2K" | 0.0504 |
| enable_image_search=false, enable_web_search=false, resolution="4K" | 0.113 |
| enable_image_search=false, enable_web_search=false, resolution="8K" | 0.3402 |
| enable_image_search=false, enable_web_search=true, resolution="1K" | 0.0476 |
| enable_image_search=false, enable_web_search=true, resolution="2K" | 0.0644 |
| enable_image_search=false, enable_web_search=true, resolution="4K" | 0.127 |
| enable_image_search=false, enable_web_search=true, resolution="8K" | 0.3542 |
| enable_image_search=true, enable_web_search=false, resolution="1K" | 0.0476 |
| enable_image_search=true, enable_web_search=false, resolution="2K" | 0.0644 |
| enable_image_search=true, enable_web_search=false, resolution="4K" | 0.127 |
| enable_image_search=true, enable_web_search=false, resolution="8K" | 0.3542 |
| enable_image_search=true, enable_web_search=true, resolution="1K" | 0.0476 |
| enable_image_search=true, enable_web_search=true, resolution="2K" | 0.0644 |
| enable_image_search=true, enable_web_search=true, resolution="4K" | 0.127 |
| enable_image_search=true, enable_web_search=true, resolution="8K" | 0.3542 |

Formula: `((params.resolution ?? "1K") == "8K" ? 0.3402 : (params.resolution ?? "1K") == "4K" ? 0.113 : (params.resolution ?? "1K") == "2K" ? 0.0504 : 0.0336) + (((params.enable_web_search ?? false) || (params.enable_image_search ?? false)) ? 0.014 : 0.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-3%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-3%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-3/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png", "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png"], "prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png', 'https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png'], 'prompt': 'Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/nano-banana-3/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png",
    "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png"
  ],
  "prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."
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
	result, err := c.Run(ctx, "google/nano-banana-3/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"images": []any{"https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/92b5656e-645a-4cc8-b35a-44e3fbb55191.png", "https://static.sandbase.ai/examples/c76458c7-64ee-4237-9b3b-0733fc744075/input/ddbfa5e0-a11c-431a-a36b-6f7c917cd77e.png"},
		"prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.",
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
| `prompt` | string | yes | The text prompt to generate an image from. default `"Make a 3 panel comic in a gritty, noir art style with high-contrast black and white inks. Put the character in a humurous scene."` |
| `background` | string |  | Background mode. auto lets the model decide from the prompt and input images; transparent returns an RGBA PNG with an alpha channel; opaque forces a solid background. one of: `auto`, `transparent`, `opaque`; default `"auto"` |
| `resolution` | string |  | The resolution of the image to generate. one of: `1K`, `2K`, `4K`, `8K`; default `"1K"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. Leave empty to keep the aspect ratio of the input image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`, `4:1`, `1:4` … |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `enable_web_search` | boolean |  | Enable Google web search grounding to provide background context for image generation. default `false` |
| `enable_image_search` | boolean |  | Enable Google image search to retrieve web images as visual background reference for generation. default `false` |

## Details

Edit or combine images with Nano Banana 3. Send images with an instruction to restyle, retouch, swap objects, or merge several inputs into one scene.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `images` | image URL[], required | — | Images to edit or combine, Image 1, Image 2, … |
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` / `4:1` / `1:4` / `8:1` / `1:8` | — | Omit to follow the first input image. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `resolution` | `1K` / `2K` / `4K` / `8K` | `1K` | Sets the per-image rate. |
| `background` | `auto` / `transparent` / `opaque` | `auto` | `transparent` returns an RGBA PNG with an alpha channel. |
| `enable_web_search` | boolean | false | Ground the image in Google Search results. |
| `enable_image_search` | boolean | false | Use image search results as visual references. |

### Billing

$0.0336 at 1K, $0.0504 at 2K, $0.113 at 4K, and $0.3402 at 8K per image, Google's list price. Input images are not metered. Turning on `enable_web_search` or `enable_image_search` adds $0.014 per request (charged once even if both are on).

| Request | 1K | 2K | 4K | 8K |
|---|---|---|---|---|
| One image | $0.0336 | $0.0504 | $0.113 | $0.3402 |

Failed runs are not charged.

### Prompting

- Say which image is the base and what each other image contributes.
- List what must not change.
- 4K and 8K requests take noticeably longer; use 1K or 2K to iterate.

### Limits

- One image per request.

### Also on SandBase

Other Nano Banana endpoints: [`google/nano-banana-3`](../nano-banana-3.md), [`google/nano-banana-2`](../nano-banana-2.md), [`google/nano-banana-2/edit`](../nano-banana-2/edit.md), [`google/nano-banana-2.1`](../nano-banana-2.1.md), [`google/nano-banana-2.1/edit`](../nano-banana-2.1/edit.md), [`google/nano-banana-pro`](../nano-banana-pro.md), [`google/nano-banana-pro/edit`](../nano-banana-pro/edit.md).

---
Machine-readable: [`catalog/models/google/nano-banana-3/edit.json`](../../../../catalog/models/google/nano-banana-3/edit.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3/edit
