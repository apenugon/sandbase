# Seedream 5.0 Lite Text to Image API: pricing, parameters and code examples

`bytedance/seedream/5.0/lite` · image generation model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/bytedance.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedream%2F5.0%2Flite#inspect)

**Price:** $0.035 per call · **Modes:** async

Seedream 5.0 Lite — Fast Text-to-Image API The lightweight version of Seedream 5.0, delivering high-quality, low-latency AI image generation from text prompts. Ideal for real-time creative tools, e-commerce visuals, and high-volume AIGC pipelines.

## Pricing

- **$0.035 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F5.0%2Flite#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseedream%2F5.0%2Flite#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seedream/5.0/lite", "aspect_ratio": "4:3", "prompt": "A pastel mint food truck selling gelato on a Mediterranean seaside promenade, a hand-painted menu board reads \"GELATO · SORBETTO\", striped awning, palm trees, bright summer afternoon, commercial photo"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seedream/5.0/lite', {'aspect_ratio': '4:3', 'prompt': 'A pastel mint food truck selling gelato on a Mediterranean seaside promenade, a hand-painted menu board reads "GELATO · SORBETTO", striped awning, palm trees, bright summer afternoon, commercial photo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bytedance/seedream/5.0/lite", {
  "aspect_ratio": "4:3",
  "prompt": "A pastel mint food truck selling gelato on a Mediterranean seaside promenade, a hand-painted menu board reads \"GELATO · SORBETTO\", striped awning, palm trees, bright summer afternoon, commercial photo"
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
	result, err := c.Run(ctx, "bytedance/seedream/5.0/lite", sandbase.Params{
		"aspect_ratio": "4:3",
		"prompt": "A pastel mint food truck selling gelato on a Mediterranean seaside promenade, a hand-painted menu board reads \"GELATO · SORBETTO\", striped awning, palm trees, bright summer afternoon, commercial photo",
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
| `prompt` | string | yes | The text prompt to generate an image from. default `"Search for the popular elegant penguin meme, the penguin dons an all-black tactical techwear suit and narrow-frame futuristic sunglasses, riding a matte silver-black checkered manta ray flying vehicle; metal braided ropes, polar snowstorm backdrop, surreal futuristic techwear style, commercial fashion blockbuster aesthetic, high-definition with strong dynamic tension."` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`; default `"1:1"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`; default `"png"` |

## Details

Seedream 5.0 Lite: the lightweight Seedream 5.0 tier, with good quality at lower latency and cost.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `1:1` | Output shape. |
| `output_format` | `jpeg` / `png` | `png` | Output file format. |

### Billing

$0.035 per image.

| Request | Price |
|---|---|
| One image | $0.035 |

Failed runs are not charged.

### Prompting

- Write subject, layout, style, then light and color.
- Quote any text that must appear.

### Limits

- One output image per request.

### Also on SandBase

Other Seedream endpoints: [`bytedance/seedream/5.0/pro`](pro.md), [`bytedance/seedream/5.0/pro/edit`](pro/edit.md), [`bytedance/seedream/5.0/lite/edit`](lite/edit.md), [`bytedance/seedream/5.0/flash`](flash.md), [`bytedance/seedream/5.0/flash/edit`](flash/edit.md), [`bytedance/seedream/4.5`](../4.5.md), [`bytedance/seedream/4.5/edit`](../4.5/edit.md).

---
Machine-readable: [`catalog/models/bytedance/seedream/5.0/lite.json`](../../../../../catalog/models/bytedance/seedream/5.0/lite.json) · Store page: https://www.sandbase.ai/model/bytedance/seedream/5.0/lite
