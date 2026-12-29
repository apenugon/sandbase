# Qwen Image Edit 2511 Multiple Angles API: pricing, parameters and code examples

`alibaba/qwen-image-edit/2511/multiple-angles` · image generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fqwen-image-edit%2F2511%2Fmultiple-angles#inspect)

**Price:** $0.035 per call · **Modes:** async

Qwen Image Edit 2511 Multiple Angles by Alibaba - AI-powered image editing, style transfer, and transformation. Edit photos with natural language instructions, remove backgrounds, change styles, and enhance images effortlessly.

## Pricing

- **$0.035 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fqwen-image-edit%2F2511%2Fmultiple-angles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fqwen-image-edit%2F2511%2Fmultiple-angles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/qwen-image-edit/2511/multiple-angles", "images": ["https://static.sandbase.ai/examples/e6ec56c5-a901-432f-912d-ce532686834f/input/8f58dc20-ff35-49fc-b7b3-8be7a98cef1f.jpg"]}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/qwen-image-edit/2511/multiple-angles', {'images': ['https://static.sandbase.ai/examples/e6ec56c5-a901-432f-912d-ce532686834f/input/8f58dc20-ff35-49fc-b7b3-8be7a98cef1f.jpg']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/qwen-image-edit/2511/multiple-angles", {
  "images": [
    "https://static.sandbase.ai/examples/e6ec56c5-a901-432f-912d-ce532686834f/input/8f58dc20-ff35-49fc-b7b3-8be7a98cef1f.jpg"
  ]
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
	result, err := c.Run(ctx, "alibaba/qwen-image-edit/2511/multiple-angles", sandbase.Params{
		"images": []any{"https://static.sandbase.ai/examples/e6ec56c5-a901-432f-912d-ce532686834f/input/8f58dc20-ff35-49fc-b7b3-8be7a98cef1f.jpg"},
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
| `seed` | integer |  | Random seed for reproducibility.  |
| `zoom` | number |  | Camera zoom/distance. 0=wide shot (far away), 5=medium shot (normal), 10=close-up (very close). default `5`; range 0–10 |
| `images` | array |  | The URL of the image to adjust camera angle for.  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the output image one of: `png`, `jpeg`; default `"png"` |
| `vertical_angle` | number |  | Vertical camera angle in degrees. -30°=low-angle shot (looking up), 0°=eye-level, 30°=elevated, 60°=high-angle, 90°=bird's-eye view (looking down). default `0`; range -30–90 |
| `horizontal_angle` | number |  | Horizontal rotation angle around the object in degrees. 0°=front view, 90°=right side, 180°=back view, 270°=left side, 360°=front view again. default `0`; range 0–360 |
| `additional_prompt` | string |  | Additional text to append to the automatically generated prompt.  |

## Details

Re-render a subject from a new camera angle. Set the rotation, tilt, and zoom and Qwen Image Edit 2511 infers the unseen sides while keeping shape, color, and branding consistent; useful for product turnarounds and character sheets.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `images` | image URL[] | — | Image(s) of the subject. |
| `output_format` | `png` / `jpeg` | `png` | Output file format. |
| `vertical_angle` | number -30–90 | 0 | Camera tilt in degrees (−30 to 90). |
| `horizontal_angle` | number 0–360 | 0 | Camera rotation around the subject in degrees (0–360). |
| `zoom` | number 0–10 | 5 | 0 is far, 10 is close. |
| `additional_prompt` | string | — | Optional extra instruction. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.035 per output image.

| Request | Price |
|---|---|
| One view | $0.035 |

Failed runs are not charged.

### Prompting

- Call once per view and keep `seed` fixed for a consistent set.
- Use a clean, well-lit input with the whole subject visible.

### Limits

- One view per request; there is no text prompt beyond `additional_prompt`.

### Also on SandBase

Related: [`alibaba/qwen-image-edit`](../../qwen-image-edit.md), [`alibaba/qwen-image-edit/2511`](../2511.md).

---
Machine-readable: [`catalog/models/alibaba/qwen-image-edit/2511/multiple-angles.json`](../../../../../catalog/models/alibaba/qwen-image-edit/2511/multiple-angles.json) · Store page: https://www.sandbase.ai/model/alibaba/qwen-image-edit/2511/multiple-angles
