# MiniMax H3 Image Highspeed Edit API: pricing, parameters and code examples

`minimax/h3-image-highspeed/edit` · image generation model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/minimax-2.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-image-highspeed%2Fedit#inspect)

**Price:** $0.051–$0.142 per run in these examples (actual price may fall outside this range) · **Modes:** async

MiniMax H3 Image Highspeed Edit is the faster version of MiniMax H3 Image Edit, editing and composing images from 1 to 16 reference images with the same parameters and 1K, 2K or 4K output.

## Pricing

- Depends on parameters (`params.images`, `params.resolution`).

| parameters | USD |
|---|---|
| resolution="1K" | 0.051 |
| resolution="2K" | 0.051 |
| resolution="4K" | 0.142 |

Formula: `((params.resolution ?? "1K") == "4K" ? 0.13 : 0.039) + 0.012 * len(params.images ?? [])`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fh3-image-highspeed%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fh3-image-highspeed%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/h3-image-highspeed/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/116c2b4d-9ddc-4bb6-a13a-3d4d06484700/input/a8fbd3b6-fda5-43e2-88e3-c150ed46526b.png"], "prompt": "Put a red knitted scarf on the dog and keep everything else", "resolution": "1K"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/h3-image-highspeed/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/116c2b4d-9ddc-4bb6-a13a-3d4d06484700/input/a8fbd3b6-fda5-43e2-88e3-c150ed46526b.png'], 'prompt': 'Put a red knitted scarf on the dog and keep everything else', 'resolution': '1K'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/h3-image-highspeed/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/116c2b4d-9ddc-4bb6-a13a-3d4d06484700/input/a8fbd3b6-fda5-43e2-88e3-c150ed46526b.png"
  ],
  "prompt": "Put a red knitted scarf on the dog and keep everything else",
  "resolution": "1K"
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
	result, err := c.Run(ctx, "minimax/h3-image-highspeed/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"images": []any{"https://static.sandbase.ai/examples/116c2b4d-9ddc-4bb6-a13a-3d4d06484700/input/a8fbd3b6-fda5-43e2-88e3-c150ed46526b.png"},
		"prompt": "Put a red knitted scarf on the dog and keep everything else",
		"resolution": "1K",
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
| `images` | array | yes | URLs of 1 to 16 reference images to edit or combine (JPG, PNG, WEBP, HEIC or HEIF; 128 to 8192 px per side).  |
| `prompt` | string | yes | The text prompt to generate an image from. default `"Put a red knitted scarf on the dog and keep everything else"` |
| `resolution` | string |  | Output resolution tier: 1K (about 1 MP), 2K (about 4 MP) or 4K (about 16 MP). one of: `1K`, `2K`, `4K`; default `"1K"` |
| `aspect_ratio` | string |  | Output aspect ratio. Leave empty to let the model choose based on the reference images and instruction. one of: `21:9`, `16:9`, `2:1`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `1:2`, `9:16` … |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`, `webp`; default `"png"` |

---
Machine-readable: [`catalog/models/minimax/h3-image-highspeed/edit.json`](../../../../catalog/models/minimax/h3-image-highspeed/edit.json) · Store page: https://www.sandbase.ai/model/minimax/h3-image-highspeed/edit
