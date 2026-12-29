# Nano Banana 2 Lite Text to Image API: pricing, parameters and code examples

`google/nano-banana-2-lite` · image generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fnano-banana-2-lite#inspect)

**Price:** $0.0336 per call · **Modes:** async

Nano Banana 2 Lite by Google - generate stunning images from text prompts with state-of-the-art AI. Supports multiple aspect ratios, styles, and high-resolution output for creative and commercial use.

## Pricing

- **$0.0336 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-2-lite#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fnano-banana-2-lite#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/nano-banana-2-lite", "aspect_ratio": "1:1", "prompt": "A chalkboard menu outside a small coffee shop, photographed straight on. The board reads exactly, one item per line: '\''BELUGA BLEND $4.10'\'', '\''OAT FLAT WHITE $5.25'\'', '\''MATCHA TONIC $6.00'\'', '\''BANANA BREAD $3.75'\''. Hand-lettered white chalk, no other text."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/nano-banana-2-lite', {'aspect_ratio': '1:1', 'prompt': "A chalkboard menu outside a small coffee shop, photographed straight on. The board reads exactly, one item per line: 'BELUGA BLEND $4.10', 'OAT FLAT WHITE $5.25', 'MATCHA TONIC $6.00', 'BANANA BREAD $3.75'. Hand-lettered white chalk, no other text."})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/nano-banana-2-lite", {
  "aspect_ratio": "1:1",
  "prompt": "A chalkboard menu outside a small coffee shop, photographed straight on. The board reads exactly, one item per line: 'BELUGA BLEND $4.10', 'OAT FLAT WHITE $5.25', 'MATCHA TONIC $6.00', 'BANANA BREAD $3.75'. Hand-lettered white chalk, no other text."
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
	result, err := c.Run(ctx, "google/nano-banana-2-lite", sandbase.Params{
		"aspect_ratio": "1:1",
		"prompt": "A chalkboard menu outside a small coffee shop, photographed straight on. The board reads exactly, one item per line: 'BELUGA BLEND $4.10', 'OAT FLAT WHITE $5.25', 'MATCHA TONIC $6.00', 'BANANA BREAD $3.75'. Hand-lettered white chalk, no other text.",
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
| `seed` | integer |  | The seed for the random number generator.  |
| `prompt` | string | yes | The text prompt to generate an image from.  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |
| `system_prompt` | string |  | Optional system instruction that steers the model's persona and output style across the request. Leave blank to omit; when provided, it is sent as the system instruction to Gemini (or as a system message on… default `""` |
| `thinking_level` | string |  | When set, enables model thinking with the given level ('minimal' or 'high') and includes thoughts in the generation. Omit to disable. one of: `minimal`, `high` |

## Details

Nano Banana 2 Lite (Gemini 3.1 Flash Lite Image) is the low-latency, lowest-cost Nano Banana tier for high-volume generation at 1K.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | — | Output frame shape. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `thinking_level` | `minimal` / `high` | — | `high` reasons more about the prompt before drawing; `minimal` is faster. |
| `system_prompt` | string | — | Optional standing instructions applied to every request. |

### Billing

$0.0336 per 1K image, Google's list price.

| Request | Price |
|---|---|
| One image | $0.0336 |

Failed runs are not charged.

### Prompting

- Keep prompts direct; use `thinking_level: high` for complex layouts.

### Limits

- Output is 1K only.

### Also on SandBase

Other Nano Banana endpoints: [`google/nano-banana-pro`](nano-banana-pro.md), [`google/nano-banana-pro/edit`](nano-banana-pro/edit.md), [`google/nano-banana-2`](nano-banana-2.md), [`google/nano-banana-2/edit`](nano-banana-2/edit.md), [`google/nano-banana-2-lite/edit`](nano-banana-2-lite/edit.md).

---
Machine-readable: [`catalog/models/google/nano-banana-2-lite.json`](../../../catalog/models/google/nano-banana-2-lite.json) · Store page: https://www.sandbase.ai/model/google/nano-banana-2-lite
