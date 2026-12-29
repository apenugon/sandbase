# Seedream 5.0 Pro Text to Image API: pricing, parameters and code examples

`bytedance/seedream/5.0/pro` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/bytedance.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedream%2F5.0%2Fpro#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** async

Seedream 5.0 Pro by Bytedance - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and high-resolution output for creative and commercial use.

## Pricing

- Depends on parameters (`params.num_images`).

| parameters | USD |
|---|---|
| num_images=1 | 0.045 |

Formula: `(params.num_images ?? 1) * 0.045`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F5.0%2Fpro#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F5.0%2Fpro#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedream/5.0/pro", "prompt": "Vibrant editorial of a model in contemporary fashion fused with West African textile patterns and beadwork, Campbell Addy bold aesthetic, saturated palette, dramatic studio lighting, celebratory cultural richness, striking contemporary portraiture"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedream/5.0/pro', {'prompt': 'Vibrant editorial of a model in contemporary fashion fused with West African textile patterns and beadwork, Campbell Addy bold aesthetic, saturated palette, dramatic studio lighting, celebratory cultural richness, striking contemporary portraiture'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bytedance/seedream/5.0/pro", {
  "prompt": "Vibrant editorial of a model in contemporary fashion fused with West African textile patterns and beadwork, Campbell Addy bold aesthetic, saturated palette, dramatic studio lighting, celebratory cultural richness, striking contemporary portraiture"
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
	result, err := c.Run(ctx, "bytedance/seedream/5.0/pro", sandbase.Params{
		"prompt": "Vibrant editorial of a model in contemporary fashion fused with West African textile patterns and beadwork, Campbell Addy bold aesthetic, saturated palette, dramatic studio lighting, celebratory cultural richness, striking contemporary portraiture",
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
| `prompt` | string | yes | The text prompt used to generate the image.  |
| `num_images` | integer |  | The number of images to generate. Currently limited to 1. default `1`; range 1–1 |
| `aspect_ratio` | string |  | The aspect ratio of the generated 2K image. Defaults to 1:1. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The file format of the generated image. one of: `jpeg`, `png`; default `"jpeg"` |

## Details

Seedream 5.0 Pro is ByteDance's top image tier: photorealistic detail, dense layouts, and reliable Chinese and English text.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |
| `num_images` | integer 1–1 | 1 | Fixed at 1. |
| `output_format` | `jpeg` / `png` | `jpeg` | Output file format. |

### Billing

$0.045 per image.

| Request | Price |
|---|---|
| One image | $0.045 |

Failed runs are not charged.

### Prompting

- Write subject, layout, style, then light and color.
- Quote any text that must appear.

### Limits

- One output image per request.

### Also on SandBase

Other Seedream endpoints: [`bytedance/seedream/5.0/pro/edit`](pro/edit.md), [`bytedance/seedream/5.0/lite`](lite.md), [`bytedance/seedream/5.0/lite/edit`](lite/edit.md), [`bytedance/seedream/5.0/flash`](flash.md), [`bytedance/seedream/5.0/flash/edit`](flash/edit.md), [`bytedance/seedream/4.5`](../4.5.md), [`bytedance/seedream/4.5/edit`](../4.5/edit.md).

---
Machine-readable: [`catalog/models/bytedance/seedream/5.0/pro.json`](../../../../../catalog/models/bytedance/seedream/5.0/pro.json) · Store page: https://www.sandbase.ai/model/bytedance/seedream/5.0/pro
