# SAM 3 Image API: pricing, parameters and code examples

`meta/sam-3/image` · image generation model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/meta.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meta%2Fsam-3%2Fimage#inspect)

**Price:** $0.005 per call · **Modes:** async

SAM 3 Image is Meta's segmentation model. It finds objects in an image from a text, point, or box prompt and returns masks and the masked image, with optional confidence scores.

## Pricing

- **$0.005 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fsam-3%2Fimage#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fsam-3%2Fimage#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/sam-3/image", "prompt": "wheel", "image": "https://raw.githubusercontent.com/facebookresearch/segment-anything-2/main/notebooks/images/truck.jpg"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/sam-3/image', {'prompt': 'wheel', 'image': 'https://raw.githubusercontent.com/facebookresearch/segment-anything-2/main/notebooks/images/truck.jpg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meta/sam-3/image", {
  "prompt": "wheel",
  "image": "https://raw.githubusercontent.com/facebookresearch/segment-anything-2/main/notebooks/images/truck.jpg"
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
	result, err := c.Run(ctx, "meta/sam-3/image", sandbase.Params{
		"prompt": "wheel",
		"image": "https://raw.githubusercontent.com/facebookresearch/segment-anything-2/main/notebooks/images/truck.jpg",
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
| `image` | string | yes | URL of the image to be segmented  |
| `prompt` | string | yes | Text prompt for segmentation default `"wheel"` |
| `max_masks` | integer |  | Maximum number of masks to return when `return_multiple_masks` is enabled. default `3`; range 1–32 |
| `apply_mask` | boolean |  | Apply the mask on the image. default `true` |
| `box_prompts` | array |  | Box prompt coordinates (x_min, y_min, x_max, y_max). Multiple boxes supported - use object_id to group boxes for the same object or leave empty for separate objects. default `[]` |
| `text_prompt` | string |  | [DEPRECATED] Use 'prompt' instead. Kept for backward compatibility.  |
| `include_boxes` | boolean |  | Whether to include bounding boxes for each mask (when available). default `false` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `point_prompts` | array |  | List of point prompts default `[]` |
| `include_scores` | boolean |  | Whether to include mask confidence scores. default `false` |
| `return_multiple_masks` | boolean |  | If True, upload and return multiple generated masks as defined by `max_masks`. default `false` |

## Details

SAM 3 segments objects in an image from a text, point, or box prompt and returns masks.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | `wheel` | What to segment, e.g. “the red car”. |
| `image` | image URL, required | — | Image to segment. JPEG, PNG, or WebP URL. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `box_prompts` | item[] | `[]` | Optional boxes. |
| `text_prompt` | string | — | [DEPRECATED] Use 'prompt' instead. |
| `include_scores` | boolean | false | Whether to include mask confidence scores. |
| `apply_mask` | boolean | true | Return the masked image. |
| `point_prompts` | item[] | `[]` | Optional points. |
| `return_multiple_masks` | boolean | false | If True, upload and return multiple generated masks as defined by `max_masks`. |
| `max_masks` | integer 1–32 | 3 | Maximum masks to return. |
| `include_boxes` | boolean | false | Whether to include bounding boxes for each mask (when available). |

### Billing

$0.005 per image.

| Request | Price |
|---|---|
| One image | $0.005 |

Failed runs are not charged.

### Also on SandBase

Related: [`meta/sam-3/3d-objects`](3d-objects.md).

---
Machine-readable: [`catalog/models/meta/sam-3/image.json`](../../../../catalog/models/meta/sam-3/image.json) · Store page: https://www.sandbase.ai/model/meta/sam-3/image
