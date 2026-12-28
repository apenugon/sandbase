# Image to Prompt API: pricing, parameters and code examples

`sandbase/image-to-prompt` · data API · SandBase · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sandbase.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase%2Fimage-to-prompt#inspect)

**Price:** $0.003 per run · **Modes:** sync

Turn a picture into a text-to-image prompt and a negative prompt, written for Midjourney, Stable Diffusion or plain natural language.

## Pricing

- **$0.003 per run** (USD)
- Formula: `0.003`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase%2Fimage-to-prompt#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase%2Fimage-to-prompt#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/image-to-prompt", "image_url": "https://example.com/beach.jpg", "style": "midjourney"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase/image-to-prompt', {'image_url': 'https://example.com/beach.jpg', 'style': 'midjourney'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase/image-to-prompt", {
  "image_url": "https://example.com/beach.jpg",
  "style": "midjourney"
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
	result, err := c.Run(ctx, "sandbase/image-to-prompt", sandbase.Params{
		"image_url": "https://example.com/beach.jpg",
		"style": "midjourney",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sandbase/image-to-prompt` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `image` | string |  | Base64 JPEG, PNG or WebP (or a data URL), up to 1.5 MB. Send this or image_url.  |
| `style` | string |  | Prompt style: natural (default), midjourney or stable-diffusion. one of: `natural`, `midjourney`, `stable-diffusion` |
| `width` | integer |  | Optional image width in pixels, used for the aspect ratio (Midjourney gets --ar).  |
| `detail` | string |  | short or detailed (default). one of: `short`, `detailed` |
| `height` | integer |  | Optional image height in pixels.  |
| `image_url` | string |  | Public https URL of the picture. Send this or image.  |

## Details

Send a picture and get back a prompt that recreates it with a text-to-image model, plus a negative prompt.

### Input

- `image_url`: a public https URL, or `image`: base64 JPEG, PNG or WebP up to 1.5 MB.
- `style`: `natural` (default), `midjourney` or `stable-diffusion`.
- `detail`: `short` or `detailed` (default).
- `width`, `height`: optional. With Midjourney, a non-square picture gets `--ar`.

### Example

```bash
curl https://api.sandbase.ai/v1/api/sandbase/image-to-prompt \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image_url":"https://example.com/beach.jpg","style":"midjourney"}'
```

The answer is in `outputs[0].data`: `prompt`, `negative_prompt`, `style`, `detail`, `aspect_ratio`, `model`.

### Price

$0.003 per call. Calls that fail (bad input, unreadable or refused picture) are not charged.

Pictures with nudity, sexual content or graphic violence are refused.

---
Machine-readable: [`catalog/models/sandbase/image-to-prompt.json`](../../../catalog/models/sandbase/image-to-prompt.json) · Store page: https://www.sandbase.ai/model/sandbase/image-to-prompt
