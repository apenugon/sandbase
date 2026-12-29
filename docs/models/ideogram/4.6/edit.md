# Ideogram 4.6 Edit API: pricing, parameters and code examples

`ideogram/4.6/edit` · image generation model · Ideogram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/ideogram.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ideogram%2F4.6%2Fedit#inspect)

**Price:** $0.008–$0.22 per run in these examples (actual price may fall outside this range) · **Modes:** async

Ideogram 4.6 Edit changes an image from a text instruction, with optional mask and reference images, keeping text rendering sharp.

## Pricing

- Depends on parameters (`params.quality`).

| parameters | USD |
|---|---|
| quality="very_low" | 0.008 |
| quality="low" | 0.03 |
| quality="medium" | 0.06 |
| quality="high" | 0.22 |

Formula: `(params.quality ?? "medium") == "high" ? 0.22 : (params.quality ?? "medium") == "low" ? 0.03 : (params.quality ?? "medium") == "very_low" ? 0.008 : 0.06`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ideogram%2F4.6%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ideogram%2F4.6%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ideogram/4.6/edit", "aspect_ratio": "16:9", "image": "https://static.sandbase.ai/examples/3ee7e615-fd9a-4e53-b457-2790e4b945ba/input/1afe56cd-80cf-44e1-a55d-3218e5c95995.png", "prompt": "add the word SALE in red"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ideogram/4.6/edit', {'aspect_ratio': '16:9', 'image': 'https://static.sandbase.ai/examples/3ee7e615-fd9a-4e53-b457-2790e4b945ba/input/1afe56cd-80cf-44e1-a55d-3218e5c95995.png', 'prompt': 'add the word SALE in red'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ideogram/4.6/edit", {
  "aspect_ratio": "16:9",
  "image": "https://static.sandbase.ai/examples/3ee7e615-fd9a-4e53-b457-2790e4b945ba/input/1afe56cd-80cf-44e1-a55d-3218e5c95995.png",
  "prompt": "add the word SALE in red"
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
	result, err := c.Run(ctx, "ideogram/4.6/edit", sandbase.Params{
		"aspect_ratio": "16:9",
		"image": "https://static.sandbase.ai/examples/3ee7e615-fd9a-4e53-b457-2790e4b945ba/input/1afe56cd-80cf-44e1-a55d-3218e5c95995.png",
		"prompt": "add the word SALE in red",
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
| `mask` | string |  | Mask matching the source dimensions. Black edits, white preserves. Must contain both regions after rounding.  |
| `seed` | integer |  | Random seed. Omit to choose automatically.  |
| `image` | string | yes | Primary source image to edit.  |
| `prompt` | string | yes | The generation or editing prompt.  |
| `quality` | string |  | Quality tier for either edit precision. Defaults to medium. one of: `very_low`, `low`, `medium`, `high`; default `"medium"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `edit_precision` | string |  | regular uses Generate; high uses Precise Edit with unchanged-pixel restoration. Both always prepare structured edit instructions. one of: `regular`, `high`; default `"regular"` |
| `reference_image_urls` | array |  | Up to four references plus the primary source, or three references plus the primary source and mask.  |

## Details

Ideogram 4.6 edit: change an image from an instruction, with an optional mask and style references.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 10,000 characters. |
| `image` | image URL, required | — | Image to edit. JPEG, PNG, or WebP URL. |
| `mask` | image URL | — | Optional mask; white areas are edited. |
| `edit_precision` | `regular` / `high` | `regular` | `high` keeps unmasked areas closer to the original. |
| `reference_image_urls` | image URL[] | — | Optional style references. |
| `quality` | `very_low` / `very_low` / `low` / `medium` / `high` | `medium` | Sets the per-image rate. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing
Per image: $0.008 very_low, $0.03 low, $0.06 medium, $0.22 high.
| Quality | Price |
|---|---|
| very_low | $0.008 |
| low | $0.03 |
| medium | $0.06 |
| high | $0.22 |
Failed runs are not charged.
### Prompting

- Use a mask for local edits.

### Also on SandBase
Related: [`ideogram/4.6`](../4.6.md), [`ideogram/4.5/edit`](../4.5/edit.md).

---
Machine-readable: [`catalog/models/ideogram/4.6/edit.json`](../../../../catalog/models/ideogram/4.6/edit.json) · Store page: https://www.sandbase.ai/model/ideogram/4.6/edit
