# Nano Banana 2.1 Edit API: pricing, parameters and code examples

`google/nano-banana-2.1/edit` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/google.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fnano-banana-2.1%2Fedit#inspect)

**Price:** $0.044–$0.153 per run in these examples (actual price may fall outside this range) · **Modes:** async

Nano Banana 2.1 Edit is Google's latest fast image editing model, fusing up to 14 reference images with stronger subject consistency and 1K to 4K output.

## Pricing

- Depends on parameters (`params.enable_image_search`, `params.enable_web_search`, `params.images`, `params.resolution`).

| parameters | USD |
|---|---|
| enable_image_search=false, enable_web_search=false, resolution="1K" | 0.044 |
| enable_image_search=false, enable_web_search=false, resolution="2K" | 0.064 |
| enable_image_search=false, enable_web_search=false, resolution="4K" | 0.139 |
| enable_image_search=false, enable_web_search=true, resolution="1K" | 0.058 |
| enable_image_search=false, enable_web_search=true, resolution="2K" | 0.078 |
| enable_image_search=false, enable_web_search=true, resolution="4K" | 0.153 |
| enable_image_search=true, enable_web_search=false, resolution="1K" | 0.058 |
| enable_image_search=true, enable_web_search=false, resolution="2K" | 0.078 |
| enable_image_search=true, enable_web_search=false, resolution="4K" | 0.153 |
| enable_image_search=true, enable_web_search=true, resolution="1K" | 0.058 |
| enable_image_search=true, enable_web_search=true, resolution="2K" | 0.078 |
| enable_image_search=true, enable_web_search=true, resolution="4K" | 0.153 |

Formula: `((params.resolution ?? "1K") == "4K" ? 0.135 : (params.resolution ?? "1K") == "2K" ? 0.06 : 0.04) + (((params.enable_web_search ?? false) || (params.enable_image_search ?? false)) ? 0.014 : 0.0) + 0.002 * len(params.images ?? [])`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-2.1%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-2.1%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-2.1/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/88fdad83-3d16-4b09-9da0-f8ce8bdca922.png", "https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/d324832d-9607-4c10-a226-b596cf215649.png"], "prompt": "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-2.1/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/88fdad83-3d16-4b09-9da0-f8ce8bdca922.png', 'https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/d324832d-9607-4c10-a226-b596cf215649.png'], 'prompt': 'Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it. Generate a realistic, full-body shot of the woman wearing the dress, with the lighting and shadows adjusted to match the outdoor environment.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/nano-banana-2.1/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/88fdad83-3d16-4b09-9da0-f8ce8bdca922.png",
    "https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/d324832d-9607-4c10-a226-b596cf215649.png"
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
	result, err := c.Run(ctx, "google/nano-banana-2.1/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"images": []any{"https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/88fdad83-3d16-4b09-9da0-f8ce8bdca922.png", "https://static.sandbase.ai/examples/99a6fd8e-c5a0-4107-85fe-28c24782d8a3/input/d324832d-9607-4c10-a226-b596cf215649.png"},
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
| `resolution` | string |  | The resolution of the image to generate. one of: `1K`, `2K`, `4K`; default `"1K"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. Leave empty to keep the aspect ratio of the input image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`, `4:1`, `1:4` … |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `enable_web_search` | boolean |  | Enable Google web search grounding to provide background context for image generation. default `false` |
| `enable_image_search` | boolean |  | Enable Google image search to retrieve web images as visual background reference for generation. default `false` |

---
Machine-readable: [`catalog/models/google/nano-banana-2.1/edit.json`](../../../../catalog/models/google/nano-banana-2.1/edit.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-2.1/edit
