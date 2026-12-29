# Flux 3 Edit API: pricing, parameters and code examples

`bfl/flux-3/edit` · image generation model · BFL · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bfl.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bfl%2Fflux-3%2Fedit#inspect)

**Price:** $0.041–$0.607 per run in these examples (actual price may fall outside this range) · **Modes:** async

FLUX 3 by Black Forest Labs edits up to 10 reference images from a text instruction, with strong prompt adherence and typography at 512px to 4K resolution tiers.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="512sq" | 0.041 |
| resolution="768sq" | 0.041 |
| resolution="1k" | 0.048 |
| resolution="2k" | 0.1 |
| resolution="4k" | 0.607 |

Formula: `(params.resolution ?? "1k") == "4k" ? 0.607 : (params.resolution ?? "1k") == "2k" ? 0.1 : ((params.resolution ?? "1k") == "512sq" || (params.resolution ?? "1k") == "768sq") ? 0.041 : 0.048`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bfl%2Fflux-3%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bfl%2Fflux-3%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bfl/flux-3/edit", "images": ["https://static.sandbase.ai/examples/569ea553-5e21-4726-8615-1ba33c57e547/input/d1285e69-70ed-44f3-9aab-44a1de9b71f4.png"], "prompt": "make the background blue"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bfl/flux-3/edit', {'images': ['https://static.sandbase.ai/examples/569ea553-5e21-4726-8615-1ba33c57e547/input/d1285e69-70ed-44f3-9aab-44a1de9b71f4.png'], 'prompt': 'make the background blue'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bfl/flux-3/edit", {
  "images": [
    "https://static.sandbase.ai/examples/569ea553-5e21-4726-8615-1ba33c57e547/input/d1285e69-70ed-44f3-9aab-44a1de9b71f4.png"
  ],
  "prompt": "make the background blue"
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
	result, err := c.Run(ctx, "bfl/flux-3/edit", sandbase.Params{
		"images": []any{"https://static.sandbase.ai/examples/569ea553-5e21-4726-8615-1ba33c57e547/input/d1285e69-70ed-44f3-9aab-44a1de9b71f4.png"},
		"prompt": "make the background blue",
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
| `images` | array | yes | Reference image URLs or data URIs, in image 1 through image 10 order. Each must be at least 256 pixels per dimension and at most 4 megapixels. The first controls auto aspect ratio.  |
| `prompt` | string | yes | The prompt to generate an image from.  |
| `resolution` | string |  | Output resolution tier. 4k can take several minutes. one of: `512sq`, `768sq`, `1k`, `2k`, `4k`; default `"1k"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"jpeg"` |

## Details

FLUX 3 by Black Forest Labs edits up to 10 reference images from an instruction, with strong prompt adherence and typography at resolution tiers from 512px to 4K.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `images` | image URL[], required | — | Images to edit, Image 1 to Image 10. |
| `resolution` | `512sq` / `768sq` / `1k` / `2k` / `4k` | `1k` | Size tier; sets the per-image rate. |
| `output_format` | `jpeg` / `png` | `jpeg` | Output file format. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |

### Billing

BFL's official per-image tiers: $0.041 for the 512 and 768 square tiers, $0.048 at 1K, $0.10 at 2K, $0.607 at 4K.

| Request | 512sq | 1k | 2k | 4k |
|---|---|---|---|---|
| One image | $0.041 | $0.048 | $0.10 | $0.607 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear and say where it goes.

### Limits

- One output image per request.

### Also on SandBase

Other FLUX 3 endpoints: [`bfl/flux-3/text-to-image`](text-to-image.md), [`bfl/flux-3/text-to-video`](text-to-video.md), [`bfl/flux-3/image-to-video`](image-to-video.md).

---
Machine-readable: [`catalog/models/bfl/flux-3/edit.json`](../../../../catalog/models/bfl/flux-3/edit.json) · Store page: https://www.sandbase.ai/model/bfl/flux-3/edit
