# Wan 2.7 Text to Image API: pricing, parameters and code examples

`alibaba/wan/2.7/text-to-image` · image generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fwan%2F2.7%2Ftext-to-image#inspect)

**Price:** $0.03 per run · **Modes:** async

Alibaba Wan 2.7 text-to-image model with high-quality generation and selectable aspect ratio.

## Pricing

- **$0.03 per run** (USD)
- Formula: `0.03`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.7%2Ftext-to-image#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.7%2Ftext-to-image#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/wan/2.7/text-to-image", "aspect_ratio": "1:1", "prompt": "A round glass terrarium on a walnut table containing a tiny Icelandic landscape: black sand, green moss hills and a miniature waterfall, macro product photo, shallow depth of field"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/wan/2.7/text-to-image', {'aspect_ratio': '1:1', 'prompt': 'A round glass terrarium on a walnut table containing a tiny Icelandic landscape: black sand, green moss hills and a miniature waterfall, macro product photo, shallow depth of field'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/wan/2.7/text-to-image", {
  "aspect_ratio": "1:1",
  "prompt": "A round glass terrarium on a walnut table containing a tiny Icelandic landscape: black sand, green moss hills and a miniature waterfall, macro product photo, shallow depth of field"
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
	result, err := c.Run(ctx, "alibaba/wan/2.7/text-to-image", sandbase.Params{
		"aspect_ratio": "1:1",
		"prompt": "A round glass terrarium on a walnut table containing a tiny Icelandic landscape: black sand, green moss hills and a miniature waterfall, macro product photo, shallow depth of field",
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
| `prompt` | string | yes | The prompt to generate an image from. default `"Flowing liquid metal in iridescent blue and gold forming an impossible Möbius strip, floating in a void with soft caustic reflections, 3D render, octane, studio lighting"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `9:21`; default `"16:9"` |

## Details

Wan 2.7's standard text-to-image tier: one finished image from a written brief, with Chinese and English prompts understood equally well. Use the Pro tier when fine detail and text rendering matter more than cost.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 10,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` / `9:21` | `16:9` | Output shape. |

### Billing

$0.03 per image, Alibaba's list price.

| Request | Price |
|---|---|
| One image | $0.03 |

Failed runs are not charged.

### Prompting

- Write subject, setting, composition, material or style, then light and color.
- Spell out any text that must appear in quotes.

> Flowing liquid metal in iridescent blue and gold forming a Möbius strip, floating in a dark void, centered studio composition, soft caustic reflections.

### Limits

- One image per request; to change an existing picture use `alibaba/wan/2.7/image-to-image`.

### Also on SandBase

Other Wan 2.7 image endpoints: [`alibaba/wan/2.7/image-to-image`](image-to-image.md), [`alibaba/wan/2.7/pro/text-to-image`](pro/text-to-image.md), [`alibaba/wan/2.7/pro/image-to-image`](pro/image-to-image.md).

---
Machine-readable: [`catalog/models/alibaba/wan/2.7/text-to-image.json`](../../../../../catalog/models/alibaba/wan/2.7/text-to-image.json) · Store page: https://www.sandbase.ai/model/alibaba/wan/2.7/text-to-image
