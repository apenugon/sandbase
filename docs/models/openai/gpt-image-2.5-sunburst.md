# GPT Image 2.5 Sunburst Text to Image API: pricing, parameters and code examples

`openai/gpt-image-2.5-sunburst` · image generation model · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openai.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-image-2.5-sunburst#inspect)

**Price:** $0.01–$1 per run in these examples (actual price may fall outside this range) · **Modes:** sync, async

GPT Image 2.5 Sunburst prioritizes visual fidelity and precision for complex image generation workflows.

## Pricing

- Depends on parameters (`params.quality`, `params.resolution`).

| parameters | USD |
|---|---|
| quality="low", resolution="1k" | 0.01 |
| quality="low", resolution="2k" | 0.02 |
| quality="low", resolution="4k" | 0.03 |
| quality="medium", resolution="1k" | 0.024 |
| quality="medium", resolution="2k" | 0.04 |
| quality="medium", resolution="4k" | 0.07 |
| quality="high", resolution="1k" | 0.09 |
| quality="high", resolution="2k" | 0.15 |
| quality="high", resolution="4k" | 0.27 |
| quality="xhigh", resolution="1k" | 0.16 |
| quality="xhigh", resolution="2k" | 0.27 |
| quality="xhigh", resolution="4k" | 0.48 |
| quality="max", resolution="1k" | 0.36 |
| quality="max", resolution="2k" | 0.6 |
| quality="max", resolution="4k" | 1 |

Formula: see the JSON record.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-image-2.5-sunburst#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-image-2.5-sunburst#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync, async (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-image-2.5-sunburst", "aspect_ratio": "16:9", "prompt": "Create a photorealistic candid photograph of an elderly sailor standing on a small fishing boat.\nHe has weathered skin with visible wrinkles, pores, and sun texture, and a few faded traditional sailor tattoos on his arms.\nHe is calmly adjusting a net while his dog sits nearby on the deck. Shot like a 35mm film photograph, medium close-up at eye level, using a 50mm lens.\nSoft coastal daylight, shallow depth of field, subtle film grain, natural color balance.\nThe image should feel honest and unposed, with real skin texture, worn materials, and everyday detail. No glamorization, no heavy retouching."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openai/gpt-image-2.5-sunburst', {'aspect_ratio': '16:9', 'prompt': 'Create a photorealistic candid photograph of an elderly sailor standing on a small fishing boat.\nHe has weathered skin with visible wrinkles, pores, and sun texture, and a few faded traditional sailor tattoos on his arms.\nHe is calmly adjusting a net while his dog sits nearby on the deck. Shot like a 35mm film photograph, medium close-up at eye level, using a 50mm lens.\nSoft coastal daylight, shallow depth of field, subtle film grain, natural color balance.\nThe image should feel honest and unposed, with real skin texture, worn materials, and everyday detail. No glamorization, no heavy retouching.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("openai/gpt-image-2.5-sunburst", {
  "aspect_ratio": "16:9",
  "prompt": "Create a photorealistic candid photograph of an elderly sailor standing on a small fishing boat.\nHe has weathered skin with visible wrinkles, pores, and sun texture, and a few faded traditional sailor tattoos on his arms.\nHe is calmly adjusting a net while his dog sits nearby on the deck. Shot like a 35mm film photograph, medium close-up at eye level, using a 50mm lens.\nSoft coastal daylight, shallow depth of field, subtle film grain, natural color balance.\nThe image should feel honest and unposed, with real skin texture, worn materials, and everyday detail. No glamorization, no heavy retouching."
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
	result, err := c.Run(ctx, "openai/gpt-image-2.5-sunburst", sandbase.Params{
		"aspect_ratio": "16:9",
		"prompt": "Create a photorealistic candid photograph of an elderly sailor standing on a small fishing boat.\nHe has weathered skin with visible wrinkles, pores, and sun texture, and a few faded traditional sailor tattoos on his arms.\nHe is calmly adjusting a net while his dog sits nearby on the deck. Shot like a 35mm film photograph, medium close-up at eye level, using a 50mm lens.\nSoft coastal daylight, shallow depth of field, subtle film grain, natural color balance.\nThe image should feel honest and unposed, with real skin texture, worn materials, and everyday detail. No glamorization, no heavy retouching.",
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
| `prompt` | string | yes | The text prompt to generate an image from. default `"Generate an image of gray tabby cat hugging an otter with an orange scarf"` |
| `quality` | string |  | Rendering quality. `xhigh` and `max` add detail at higher latency and cost. one of: `low`, `medium`, `high`, `xhigh`, `max`; default `"high"` |
| `resolution` | string |  | The resolution of the generated image. Leave unset to preserve the provider's standard dimensions. one of: `1k`, `2k`, `4k` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `1:1`, `1:2`, `2:1`, `1:3`, `3:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16` …; default `"1:1"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`, `webp`; default `"png"` |

## Details

GPT Image 2.5 Sunburst is the fidelity-first GPT Image 2.5 tier, for complex scenes, dense text, and precise layouts. Five quality levels and 1K to 4K output let you trade cost for detail.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `quality` | `low` / `medium` / `high` / `xhigh` / `max` | `high` | Higher quality costs more; `high` is the default. |
| `resolution` | `1k` / `2k` / `4k` | — | Output size tier; omit for 1K. |
| `aspect_ratio` | `1:1` / `1:2` / `2:1` / `1:3` / `3:1` / `2:3` / `3:2` / `3:4` / `4:3` / `4:5` / `5:4` / `9:16` / `16:9` / `9:21` / `21:9` | `1:1` | Output frame shape. |
| `output_format` | `jpeg` / `png` / `webp` | `png` | Output file format. |

### Billing

Price depends on quality and resolution, per image:

| Quality | 1k | 2k | 4k |
|---|---|---|---|
| low | $0.01 | $0.02 | $0.03 |
| medium | $0.024 | $0.04 | $0.07 |
| high (default) | $0.09 | $0.15 | $0.27 |
| xhigh | $0.16 | $0.27 | $0.48 |
| max | $0.36 | $0.60 | $1.00 |

Failed runs are not charged.

### Prompting

- Write the prompt as a full brief; quote any text that must appear.
- Draft at `low` or `medium`, then rerun at `high`.

### Limits

- One image per request.

### Also on SandBase

Other GPT Image endpoints: [`openai/gpt-image-2.5-sunburst/edit`](gpt-image-2.5-sunburst/edit.md), [`openai/gpt-image-2.5-flare`](gpt-image-2.5-flare.md), [`openai/gpt-image-2.5-flare/edit`](gpt-image-2.5-flare/edit.md), [`openai/gpt-image-2`](gpt-image-2.md), [`openai/gpt-image-2/edit`](gpt-image-2/edit.md).

---
Machine-readable: [`catalog/models/openai/gpt-image-2.5-sunburst.json`](../../../catalog/models/openai/gpt-image-2.5-sunburst.json) · Store page: https://www.sandbase.ai/model/openai/gpt-image-2.5-sunburst
