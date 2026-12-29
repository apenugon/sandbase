# Meta Muse Image 2 Edit API: pricing, parameters and code examples

`meta/muse-image-2/edit` · image generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meta.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meta%2Fmuse-image-2%2Fedit#inspect)

**Price:** $0.01–$0.1 per run in these examples (actual price may fall outside this range) · **Modes:** async

Edit or combine up to 10 reference images with a text prompt using Meta Muse Image 2.

## Pricing

- Depends on parameters (`params.num_images`).

| parameters | USD |
|---|---|
| num_images=1 | 0.01 |
| num_images=10 | 0.1 |

Formula: `(params.num_images ?? 1) * 0.01`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fmuse-image-2%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fmuse-image-2%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/muse-image-2/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/0b3c5a95-fc21-4877-9bc9-94d77db84855/input/a58a60bb-49f3-4517-bee1-a02eb5378097.webp"], "prompt": "Turn this into a watercolor painting while keeping the composition and the person'\''s expression"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/muse-image-2/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/0b3c5a95-fc21-4877-9bc9-94d77db84855/input/a58a60bb-49f3-4517-bee1-a02eb5378097.webp'], 'prompt': "Turn this into a watercolor painting while keeping the composition and the person's expression"})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meta/muse-image-2/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/0b3c5a95-fc21-4877-9bc9-94d77db84855/input/a58a60bb-49f3-4517-bee1-a02eb5378097.webp"
  ],
  "prompt": "Turn this into a watercolor painting while keeping the composition and the person's expression"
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
	result, err := c.Run(ctx, "meta/muse-image-2/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"images": []any{"https://static.sandbase.ai/examples/0b3c5a95-fc21-4877-9bc9-94d77db84855/input/a58a60bb-49f3-4517-bee1-a02eb5378097.webp"},
		"prompt": "Turn this into a watercolor painting while keeping the composition and the person's expression",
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
| `images` | array | yes | Reference images to edit or combine (1-10).  |
| `prompt` | string | yes | Describe the edit to apply to the input images.  |
| `num_images` | integer |  | Number of images to generate (1-10). Billed per image. default `1`; range 1–10 |
| `aspect_ratio` | string |  | Aspect ratio of the output image. Omit to let the model choose (edit follows the first input image). one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | File format of the output image. one of: `webp`, `jpeg`, `png`; default `"webp"` |

## Details

Meta Muse Image 2 edits or combines up to 10 reference images following a text prompt.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the change to make. |
| `images` | image URL[] (1–10), required | — | Images to edit or combine. |
| `aspect_ratio` | `21:9` … `9:16` (10 options) | — | Omit to follow the first input image. |
| `num_images` | integer 1–10 | 1 | Billed per image. |
| `output_format` | `webp` / `jpeg` / `png` | `webp` | Output file format. |
### Billing
$0.01 per generated image. Input images are not billed.
| Request | Price |
|---|---:|
| 1 image (default) | $0.01 |
| 4 images | $0.04 |
| 10 images | $0.10 |
Failed runs are not charged.
### Also on SandBase
[`meta/muse-image-2/text-to-image`](text-to-image.md) for generating images from text.

---
Machine-readable: [`catalog/models/meta/muse-image-2/edit.json`](../../../../catalog/models/meta/muse-image-2/edit.json) · Store page: https://www.sandbase.ai/model/meta/muse-image-2/edit
