# Kling Image O3 Edit API: pricing, parameters and code examples

`kwaivgi/kling-image/o3/edit` · image generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-image%2Fo3%2Fedit#inspect)

**Price:** $0.028–$0.056 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling Image O3 Edit by Kuaishou edits or recomposes images from a text instruction using up to 10 reference images, with 1K, 2K, or 4K output.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="1K" | 0.028 |
| resolution="2K" | 0.028 |
| resolution="4K" | 0.056 |

Formula: `(params.resolution ?? "1K") == "4K" ? 0.056 : 0.028`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-image%2Fo3%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-image%2Fo3%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-image/o3/edit", "images": ["https://static.sandbase.ai/examples/1a588da4-8a64-49ca-ad13-6a2efe9bf164/input/e4cacf41-40f9-4c26-b397-7862af7bd5d9.png"], "prompt": "Transform into photorealistic 3D render, add proper lighting and shadows, realistic materials and textures, maintain exact proportions and design from sketch, product visualization quality"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-image/o3/edit', {'images': ['https://static.sandbase.ai/examples/1a588da4-8a64-49ca-ad13-6a2efe9bf164/input/e4cacf41-40f9-4c26-b397-7862af7bd5d9.png'], 'prompt': 'Transform into photorealistic 3D render, add proper lighting and shadows, realistic materials and textures, maintain exact proportions and design from sketch, product visualization quality'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-image/o3/edit", {
  "images": [
    "https://static.sandbase.ai/examples/1a588da4-8a64-49ca-ad13-6a2efe9bf164/input/e4cacf41-40f9-4c26-b397-7862af7bd5d9.png"
  ],
  "prompt": "Transform into photorealistic 3D render, add proper lighting and shadows, realistic materials and textures, maintain exact proportions and design from sketch, product visualization quality"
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
	result, err := c.Run(ctx, "kwaivgi/kling-image/o3/edit", sandbase.Params{
		"images": []any{"https://static.sandbase.ai/examples/1a588da4-8a64-49ca-ad13-6a2efe9bf164/input/e4cacf41-40f9-4c26-b397-7862af7bd5d9.png"},
		"prompt": "Transform into photorealistic 3D render, add proper lighting and shadows, realistic materials and textures, maintain exact proportions and design from sketch, product visualization quality",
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
| `images` | array | yes | List of reference images. Reference images in prompt using @Image1, @Image2, etc. (1-indexed). Max 10 images.  |
| `prompt` | string | yes | Text prompt for image generation. Reference images using @Image1, @Image2, etc. (or @Image if only one image). Max 2500 characters.  |
| `resolution` | string |  | Image generation resolution. 1K: standard, 2K: high-res, 4K: ultra high-res. one of: `1K`, `2K`, `4K`; default `"1K"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`; default `"16:9"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |

## Details

Kling Image O3 edit: change or combine images with an instruction, up to 4K.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `images` | image URL[], required | — | Images to edit or combine, @Image1, @Image2, … |
| `resolution` | `1K` / `2K` / `4K` | `1K` | Sets the per-image rate. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `16:9` | Output shape. |

### Billing

$0.028 per image at 1K or 2K and $0.056 at 4K.

| Request | 1K | 2K | 4K |
|---|---|---|---|
| One image | $0.028 | $0.028 | $0.056 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear.

### Limits

- One image per request.

### Also on SandBase

Related: [`kwaivgi/kling-image/o3`](../o3.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-image/o3/edit.json`](../../../../../catalog/models/kwaivgi/kling-image/o3/edit.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-image/o3/edit
