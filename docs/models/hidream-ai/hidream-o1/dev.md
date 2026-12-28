# HiDream O1 Dev API: pricing, parameters and code examples

`hidream-ai/hidream-o1/dev` · image generation model · HiDream · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/hidream.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hidream-ai%2Fhidream-o1%2Fdev#inspect)

**Price:** $0.02 per call · **Modes:** async

Hidream O1 Dev by hidream-ai - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and high-resolution output for creative and commercial use.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hidream-ai%2Fhidream-o1%2Fdev#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hidream-ai%2Fhidream-o1%2Fdev#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hidream-ai/hidream-o1/dev", "prompt": "A cinematic product photo of a ceramic mug on a marble counter, soft window light, shallow depth of field."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hidream-ai/hidream-o1/dev', {'prompt': 'A cinematic product photo of a ceramic mug on a marble counter, soft window light, shallow depth of field.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hidream-ai/hidream-o1/dev", {
  "prompt": "A cinematic product photo of a ceramic mug on a marble counter, soft window light, shallow depth of field."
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
	result, err := c.Run(ctx, "hidream-ai/hidream-o1/dev", sandbase.Params{
		"prompt": "A cinematic product photo of a ceramic mug on a marble counter, soft window light, shallow depth of field.",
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
| `seed` | integer |  | Random seed for reproducible generation.  |
| `images` | array |  | Optional reference images. Use none for text-to-image, one for image editing, or multiple for subject-driven personalization. default `[]` |
| `prompt` | string | yes | Text prompt for image generation, editing, or subject-driven personalization.  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`; default `"16:9"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |

## Details

HiDream O1 Dev generates images from a prompt, or edits when you pass `images`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `16:9` | Output shape. |
| `images` | image URL[] | `[]` | Images to edit or combine, Image 1, Image 2, … |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |

### Billing

$0.02 per image.

| Request | Price |
|---|---|
| One image | $0.02 |

Failed runs are not charged.

### Prompting

- Quote any text that must appear.

---
Machine-readable: [`catalog/models/hidream-ai/hidream-o1/dev.json`](../../../../catalog/models/hidream-ai/hidream-o1/dev.json) · Store page: https://www.sandbase.ai/model/hidream-ai/hidream-o1/dev
