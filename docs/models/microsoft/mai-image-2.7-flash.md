# MAI Image 2.7 Flash Text to Image API: pricing, parameters and code examples

`microsoft/mai-image-2.7-flash` · image generation model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/microsoft.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-image-2.7-flash#inspect)

**Price:** $0.025 per run · **Modes:** async

MAI Image 2.7 Flash by Microsoft turns a text prompt into a high-quality image, with optional transparent background.

## Pricing

- **$0.025 per run** (USD)
- Formula: `0.025`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-image-2.7-flash#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-image-2.7-flash#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-image-2.7-flash", "aspect_ratio": "16:9", "prompt": "A golden retriever wearing a yellow raincoat on a rainy city street, cinematic photo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/mai-image-2.7-flash', {'aspect_ratio': '16:9', 'prompt': 'A golden retriever wearing a yellow raincoat on a rainy city street, cinematic photo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("microsoft/mai-image-2.7-flash", {
  "aspect_ratio": "16:9",
  "prompt": "A golden retriever wearing a yellow raincoat on a rainy city street, cinematic photo"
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
	result, err := c.Run(ctx, "microsoft/mai-image-2.7-flash", sandbase.Params{
		"aspect_ratio": "16:9",
		"prompt": "A golden retriever wearing a yellow raincoat on a rainy city street, cinematic photo",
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
| `prompt` | string | yes | Text description of the image.  |
| `background` | string |  | transparent returns an alpha channel (png or webp output). one of: `opaque`, `transparent`; default `"opaque"` |
| `aspect_ratio` | string |  | Output shape, about 1-2 megapixels. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`; default `"1:1"` |
| `output_format` | string |  | Image file format. one of: `png`, `jpeg`, `webp`; default `"png"` |

## Details

MAI Image 2.7 Flash is the faster, lower-cost tier of Microsoft's MAI-Image-2.7 model. It turns a text prompt into a photorealistic or illustrated image, with optional transparent background.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | What to draw. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `1:1` | Output shape. |
| `background` | `opaque` / `transparent` | `opaque` | `transparent` needs png or webp. |
| `output_format` | `png` / `jpeg` / `webp` | `png` | File format. |
### Billing
$0.025 per image. Failed runs are not charged.
### Also on SandBase
Related: [`microsoft/mai-image-2.7-flash/edit`](mai-image-2.7-flash/edit.md), [`microsoft/mai-image-2.5/edit`](mai-image-2.5/edit.md).

---
Machine-readable: [`catalog/models/microsoft/mai-image-2.7-flash.json`](../../../catalog/models/microsoft/mai-image-2.7-flash.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-image-2.7-flash
