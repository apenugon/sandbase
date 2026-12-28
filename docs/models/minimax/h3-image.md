# MiniMax H3 Image Text to Image API: pricing, parameters and code examples

`minimax/h3-image` · image generation model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/minimax-2.md) · [Browse by type](../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-image#inspect)

**Price:** $0.023–$0.07 per run in these examples (actual price may fall outside this range) · **Modes:** async

MiniMax H3 Image is MiniMax's flagship image generation model from the H3 family, turning text prompts into detailed, photorealistic images with built-in prompt enhancement, aspect ratios from 1:3 to 3:1 and 1K, 2K or 4K output.

## Pricing

- Depends on parameters (`params.resolution`).

| parameters | USD |
|---|---|
| resolution="1K" | 0.023 |
| resolution="2K" | 0.023 |
| resolution="4K" | 0.07 |

Formula: `((params.resolution ?? "1K") == "4K" ? 0.07 : 0.023)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fh3-image#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fh3-image#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/h3-image", "aspect_ratio": "16:9", "prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light", "resolution": "1K"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/h3-image', {'aspect_ratio': '16:9', 'prompt': 'A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light', 'resolution': '1K'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/h3-image", {
  "aspect_ratio": "16:9",
  "prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light",
  "resolution": "1K"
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
	result, err := c.Run(ctx, "minimax/h3-image", sandbase.Params{
		"aspect_ratio": "16:9",
		"prompt": "A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light",
		"resolution": "1K",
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
| `prompt` | string | yes | The text prompt to generate an image from. default `"A rustic farm-to-table feast on a weathered wooden table, overhead food photograph, warm side light"` |
| `resolution` | string |  | Output resolution tier: 1K (about 1 MP), 2K (about 4 MP) or 4K (about 16 MP). one of: `1K`, `2K`, `4K`; default `"1K"` |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `21:9`, `16:9`, `2:1`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `1:2`, `9:16` …; default `"1:1"` |
| `output_format` | string |  | The format of the generated image. one of: `jpeg`, `png`, `webp`; default `"png"` |

---
Machine-readable: [`catalog/models/minimax/h3-image.json`](../../../catalog/models/minimax/h3-image.json) · Store page: https://www.sandbase.ai/model/minimax/h3-image
