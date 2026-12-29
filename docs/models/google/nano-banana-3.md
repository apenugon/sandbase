# Nano Banana 3 Text to Image API: pricing, parameters and code examples

`google/nano-banana-3` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fnano-banana-3#inspect)

**Price:** $0.0336–$0.3542 per run in these examples (actual price may fall outside this range) · **Modes:** async

Nano Banana 3 is Google's most precise fast image generation model, with native 1K to 8K output, extreme aspect ratios and optional web and image search grounding.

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

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-3#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-3#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-3", "aspect_ratio": "16:9", "prompt": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-3', {'aspect_ratio': '16:9', 'prompt': 'Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/nano-banana-3", {
  "aspect_ratio": "16:9",
  "prompt": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "google/nano-banana-3", sandbase.Params{
		"aspect_ratio": "16:9",
		"prompt": "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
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
| `prompt` | string | yes | The text prompt to generate an image from. default `"A photo of a close-up portrait of an elderly Japanese ceramicist with deep, sun-etched wrinkles and a warm, knowing smile. He is carefully inspecting a freshly glazed tea bowl. The setting is his rustic, sun-drenched workshop. The scene is illuminated by soft, golden hour light streaming through a window, highlighting the fine texture of the clay. Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh). The overall mood is serene and masterful. Vertical portrait orientation."` |
| `background` | string |  | Background mode. auto lets the model decide from the prompt and input images; transparent returns an RGBA PNG with an alpha channel; opaque forces a solid background. one of: `auto`, `transparent`, `opaque`; default `"auto"` |
| `resolution` | string |  | The resolution of the image to generate. one of: `1K`, `2K`, `4K`, `8K`; default `"1K"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`, `4:1`, `1:4` …; default `"1:1"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `enable_web_search` | boolean |  | Enable Google web search grounding to provide background context for image generation. default `false` |
| `enable_image_search` | boolean |  | Enable Google image search to retrieve web images as visual background reference for generation. default `false` |

## Details

Nano Banana 3 (`gemini-nano-banana-3`) is Google's image model with 1K to 8K output, extreme aspect ratios up to 8:1, and optional web and image search grounding.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` / `4:1` / `1:4` / `8:1` / `1:8` | `1:1` | Output frame shape. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `resolution` | `1K` / `2K` / `4K` / `8K` | `1K` | Sets the per-image rate. |
| `background` | `auto` / `transparent` / `opaque` | `auto` | `transparent` returns an RGBA PNG with an alpha channel. |
| `enable_web_search` | boolean | false | Ground the image in Google Search results. |
| `enable_image_search` | boolean | false | Use image search results as visual references. |

### Billing

$0.0336 at 1K, $0.0504 at 2K, $0.113 at 4K, and $0.3402 at 8K per image, Google's list price. Turning on `enable_web_search` or `enable_image_search` adds $0.014 per request (charged once even if both are on).

| Request | 1K | 2K | 4K | 8K |
|---|---|---|---|---|
| One image | $0.0336 | $0.0504 | $0.113 | $0.3402 |

Failed runs are not charged.

### Prompting

- Turn on `enable_web_search` for real places, products, or events.
- Quote all text that must appear.
- 4K and 8K requests take noticeably longer; use 1K or 2K to iterate.

### Limits

- One image per request.

### Also on SandBase

Other Nano Banana endpoints: [`google/nano-banana-3/edit`](nano-banana-3/edit.md), [`google/nano-banana-2`](nano-banana-2.md), [`google/nano-banana-2/edit`](nano-banana-2/edit.md), [`google/nano-banana-2.1`](nano-banana-2.1.md), [`google/nano-banana-2.1/edit`](nano-banana-2.1/edit.md), [`google/nano-banana-pro`](nano-banana-pro.md), [`google/nano-banana-pro/edit`](nano-banana-pro/edit.md).

---
Machine-readable: [`catalog/models/google/nano-banana-3.json`](../../../catalog/models/google/nano-banana-3.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-3
