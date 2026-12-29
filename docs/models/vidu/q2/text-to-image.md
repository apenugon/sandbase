# Vidu Q2 Text to Image API: pricing, parameters and code examples

`vidu/q2/text-to-image` · image generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/vidu.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Ftext-to-image#inspect)

**Price:** $0.1 per run · **Modes:** async

Vidu Q2 text-to-image generates an image from a text prompt in 16:9, 9:16 or 1:1.

## Pricing

- **$0.1 per run** (USD)
- Formula: `0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vidu%2Fq2%2Ftext-to-image#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vidu%2Fq2%2Ftext-to-image#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q2/text-to-image", "prompt": "A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q2/text-to-image', {'prompt': 'A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vidu/q2/text-to-image", {
  "prompt": "A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon."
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
	result, err := c.Run(ctx, "vidu/q2/text-to-image", sandbase.Params{
		"prompt": "A majestic dragon perches on the mountaintop, its eyes fixed intently on a small baby dragon.",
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
| `seed` | integer |  | Random seed for generation  |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `1:1`, `9:16`; default `"16:9"` |

## Details

Vidu Q2 text-to-image generates an image from a text prompt in 16:9, 9:16 or 1:1.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `16:9` / `1:1` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay a flat price per image:
| Output | Price |
|---|---|
| 1 image | $0.10 |
Failed runs are not charged.
### Prompting
- Describe subject, setting, lighting and style in one or two sentences.
### Also on SandBase
Related: [`vidu/q2/image-to-video/pro`](image-to-video/pro.md), [`vidu/q2/image-to-video/turbo`](image-to-video/turbo.md), [`vidu/q2/reference-to-image`](reference-to-image.md), [`vidu/q4/image-to-video`](../q4/image-to-video.md), [`vidu/q3/text-to-video`](../q3/text-to-video.md).

---
Machine-readable: [`catalog/models/vidu/q2/text-to-image.json`](../../../../catalog/models/vidu/q2/text-to-image.json) · Store page: https://www.sandbase.ai/model/vidu/q2/text-to-image
