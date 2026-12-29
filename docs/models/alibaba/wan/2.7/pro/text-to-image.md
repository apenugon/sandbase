# Wan 2.7 Pro Text to Image API: pricing, parameters and code examples

`alibaba/wan/2.7/pro/text-to-image` · image generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fwan%2F2.7%2Fpro%2Ftext-to-image#inspect)

**Price:** $0.075 per run · **Modes:** async

Alibaba Wan 2.7 Pro text-to-image model with enhanced quality and selectable aspect ratio.

## Pricing

- **$0.075 per run** (USD)
- Formula: `0.075`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.7%2Fpro%2Ftext-to-image#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.7%2Fpro%2Ftext-to-image#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/wan/2.7/pro/text-to-image", "aspect_ratio": "4:3", "prompt": "Architectural photo of a Moorish courtyard in Seville, blue-and-white geometric tiles, a small marble fountain, an orange tree in a terracotta pot, carved arches, soft morning light, wide angle"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/wan/2.7/pro/text-to-image', {'aspect_ratio': '4:3', 'prompt': 'Architectural photo of a Moorish courtyard in Seville, blue-and-white geometric tiles, a small marble fountain, an orange tree in a terracotta pot, carved arches, soft morning light, wide angle'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/wan/2.7/pro/text-to-image", {
  "aspect_ratio": "4:3",
  "prompt": "Architectural photo of a Moorish courtyard in Seville, blue-and-white geometric tiles, a small marble fountain, an orange tree in a terracotta pot, carved arches, soft morning light, wide angle"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "alibaba/wan/2.7/pro/text-to-image", sandbase.Params{
		"aspect_ratio": "4:3",
		"prompt": "Architectural photo of a Moorish courtyard in Seville, blue-and-white geometric tiles, a small marble fountain, an orange tree in a terracotta pot, carved arches, soft morning light, wide angle",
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
| `prompt` | string | yes | The prompt to generate an image from. default `"A futuristic glass library building with organic curved walls surrounded by cherry blossom trees, blue sky with scattered clouds, architectural visualization, golden ratio composition"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `9:21`; default `"16:9"` |

## Details

Wan 2.7 Pro renders a written brief at higher fidelity than the standard tier, with sharper fine detail and more reliable text in the image. Chinese and English prompts are both supported.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 10,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` / `9:21` | `16:9` | Output shape. |

### Billing

$0.075 per image, Alibaba's list price.

| Request | Price |
|---|---|
| One image | $0.075 |

Failed runs are not charged.

### Prompting

- Put the main subject first, then layout, materials, and lighting.
- Quote any text that must be rendered, and say where it goes.

> A glass library with organic curved walls among cherry trees, blue sky with scattered clouds, architectural visualization, golden-ratio composition.

### Limits

- One image per request.

### Also on SandBase

Other Wan 2.7 image endpoints: [`alibaba/wan/2.7/text-to-image`](../text-to-image.md), [`alibaba/wan/2.7/image-to-image`](../image-to-image.md), [`alibaba/wan/2.7/pro/image-to-image`](image-to-image.md).

---
Machine-readable: [`catalog/models/alibaba/wan/2.7/pro/text-to-image.json`](../../../../../../catalog/models/alibaba/wan/2.7/pro/text-to-image.json) · Store page: https://www.sandbase.ai/model/alibaba/wan/2.7/pro/text-to-image
