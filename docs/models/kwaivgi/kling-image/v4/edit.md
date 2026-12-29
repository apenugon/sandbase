# Kling Image V4 Edit API: pricing, parameters and code examples

`kwaivgi/kling-image/v4/edit` · image generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-image%2Fv4%2Fedit#inspect)

**Price:** $0.066–$1.416 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling Image V4 Edit by Kuaishou edits or recomposes 1 to 10 reference images from a text instruction at native 2K, 4K or 8K resolution.

## Pricing

- Depends on parameters (`params.images`, `params.num_images`, `params.resolution`).

| parameters | USD |
|---|---|
| num_images=1, resolution="2K" | 0.066 |
| num_images=1, resolution="4K" | 0.097 |
| num_images=1, resolution="8K" | 0.16 |
| num_images=9, resolution="2K" | 0.57 |
| num_images=9, resolution="4K" | 0.849 |
| num_images=9, resolution="8K" | 1.416 |

Formula: `(params.num_images ?? 1) * ((params.resolution ?? "2K") == "8K" ? 0.157 : (params.resolution ?? "2K") == "4K" ? 0.094 : 0.063) + len(params.images ?? []) * 0.003`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-image%2Fv4%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-image%2Fv4%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-image/v4/edit", "aspect_ratio": "16:9", "images": ["https://static.sandbase.ai/examples/af741566-8852-406d-be61-8044f265442c/input/ceb31edd-5be2-40d9-a2fa-7be80bf0160b.png"], "prompt": "Place the sneaker from @Image1 on a mossy rock beside a mountain stream at dawn, soft mist, keep the shoe design, colours and the KITO heel tab exactly."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-image/v4/edit', {'aspect_ratio': '16:9', 'images': ['https://static.sandbase.ai/examples/af741566-8852-406d-be61-8044f265442c/input/ceb31edd-5be2-40d9-a2fa-7be80bf0160b.png'], 'prompt': 'Place the sneaker from @Image1 on a mossy rock beside a mountain stream at dawn, soft mist, keep the shoe design, colours and the KITO heel tab exactly.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-image/v4/edit", {
  "aspect_ratio": "16:9",
  "images": [
    "https://static.sandbase.ai/examples/af741566-8852-406d-be61-8044f265442c/input/ceb31edd-5be2-40d9-a2fa-7be80bf0160b.png"
  ],
  "prompt": "Place the sneaker from @Image1 on a mossy rock beside a mountain stream at dawn, soft mist, keep the shoe design, colours and the KITO heel tab exactly."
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
	result, err := c.Run(ctx, "kwaivgi/kling-image/v4/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"images": []any{"https://static.sandbase.ai/examples/af741566-8852-406d-be61-8044f265442c/input/ceb31edd-5be2-40d9-a2fa-7be80bf0160b.png"},
		"prompt": "Place the sneaker from @Image1 on a mossy rock beside a mountain stream at dawn, soft mist, keep the shoe design, colours and the KITO heel tab exactly.",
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
| `images` | array | yes | 1-10 reference images (JPG/PNG, up to 30 MB, min 300 px, aspect ratio 2:5-5:2), referenced as @Image1, @Image2, ...  |
| `prompt` | string | yes | Describe the image. Refer to reference images as @Image1, @Image2, ...  |
| `num_images` | integer |  | Number of independent images to generate (1-9). default `1`; range 1–9 |
| `resolution` | string |  | Output resolution. 8K is native ultra-high resolution. one of: `2K`, `4K`, `8K`; default `"2K"` |
| `aspect_ratio` | string |  | Output frame shape. auto picks one from the prompt and references. one of: `auto`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `3:2`, `2:3`, `21:9`; default `"auto"` |

## Details

Kling Image V4 Edit edits or recomposes 1–10 reference images from a text instruction, at native 2K, 4K or 8K.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Refer to inputs as `@Image1`, `@Image2`, … |
| `images` | image URL[], required | — | 1–10 images (JPG/PNG, up to 30 MB, at least 300 px per side, aspect ratio 2:5–5:2). |
| `aspect_ratio` | `auto` / `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `3:2` / `2:3` / `21:9` | `auto` | `auto` picks a shape from the prompt and references. |
| `resolution` | `2K` / `4K` / `8K` | `2K` | Native output resolution. |
| `num_images` | 1–9 | 1 | Independent images, each billed. |
### Billing
Per output image by resolution, plus $0.003 per reference image.
| Request | Price |
|---|---|
| 1 reference, 2K (default) | $0.066 |
| 3 references, 4K | $0.103 |
| 1 reference, 8K | $0.160 |
Failed runs are not charged.
### Prompting
- Say what to change and what to keep, e.g. "put the bottle from @Image1 on the table in @Image2, keep its label".
### Also on SandBase
Other Kling Image V4 endpoints: [`kwaivgi/kling-image/v4`](../v4.md), `kwaivgi/kling-image/v4/edit`, [`kwaivgi/kling-image/v4/long-image`](long-image.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-image/v4/edit.json`](../../../../../catalog/models/kwaivgi/kling-image/v4/edit.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-image/v4/edit
