# Vidu 2.0 Image to Video API: pricing, parameters and code examples

`vidu/2.0/image-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/vidu.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Fimage-to-video#inspect)

**Price:** $0.3 per run · **Modes:** async

Vidu 2.0 image-to-video animates a first-frame image into a 4 second clip from a text prompt, with adjustable motion strength.

## Pricing

- **$0.3 per run** (USD)
- Formula: `0.30`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vidu%2F2.0%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vidu%2F2.0%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/image-to-video", "prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.", "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/2.0/image-to-video', {'prompt': 'A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.', 'image': 'https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vidu/2.0/image-to-video", {
  "prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.",
  "image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp"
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
	result, err := c.Run(ctx, "vidu/2.0/image-to-video", sandbase.Params{
		"prompt": "A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage. She wears a black leather jacket, a long red dress, and black boots, and carries a black purse.",
		"image": "https://static.sandbase.ai/examples/shengshu/vidu/2.0/image-to-video/input_image_0.webp",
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
| `image` | string | yes | URL of the image to use as the first frame  |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |

## Details

Vidu 2.0 image-to-video animates a first-frame image into a 4 second clip from a text prompt, with adjustable motion strength.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
### Billing
You pay a flat price per image:
| Output | Price |
|---|---|
| 1 image | $0.30 |
Failed runs are not charged.
### Prompting
- Describe the motion and camera in one or two sentences.
### Also on SandBase
Related: [`vidu/2.0/reference-to-image`](reference-to-image.md), [`vidu/2.0/reference-to-video`](reference-to-video.md), [`vidu/2.0/start-end-to-video`](start-end-to-video.md), [`vidu/q4/image-to-video`](../q4/image-to-video.md), [`vidu/q3/text-to-video`](../q3/text-to-video.md).

---
Machine-readable: [`catalog/models/vidu/2.0/image-to-video.json`](../../../../catalog/models/vidu/2.0/image-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/2.0/image-to-video
