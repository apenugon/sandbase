# Kling V2.5 Turbo Standard Image to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v2.5-turbo/standard/image-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fv2.5-turbo%2Fstandard%2Fimage-to-video#inspect)

**Price:** $0.21–$0.42 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling V2.5 Turbo Standard Image to Video by Kuaishou animates a start image into a 5 or 10 second 720p video.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=5 | 0.21 |
| duration=10 | 0.42 |

Formula: `(params.duration ?? 5) * 0.042`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv2.5-turbo%2Fstandard%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv2.5-turbo%2Fstandard%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v2.5-turbo/standard/image-to-video", "image": "https://static.sandbase.ai/examples/e4ba3afb-2028-4b80-9685-5dfc3c506634/input/ba3214f2-96a8-4a28-b7e4-a4250999105e.jpg", "prompt": "Fine grains of salt drift across the flats in a slow, low wind, streaming past the figure'\''s feet. The figure'\''s robe ripples. Light crawls down the face of the monolith as the sun rises millimeter by millimeter — a slow wash of coral replacing indigo. The figure tilts their head upward. Camera creeps forward almost imperceptibly. Monumental, spiritual, glacial."}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v2.5-turbo/standard/image-to-video', {'image': 'https://static.sandbase.ai/examples/e4ba3afb-2028-4b80-9685-5dfc3c506634/input/ba3214f2-96a8-4a28-b7e4-a4250999105e.jpg', 'prompt': "Fine grains of salt drift across the flats in a slow, low wind, streaming past the figure's feet. The figure's robe ripples. Light crawls down the face of the monolith as the sun rises millimeter by millimeter — a slow wash of coral replacing indigo. The figure tilts their head upward. Camera creeps forward almost imperceptibly. Monumental, spiritual, glacial."})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/v2.5-turbo/standard/image-to-video", {
  "image": "https://static.sandbase.ai/examples/e4ba3afb-2028-4b80-9685-5dfc3c506634/input/ba3214f2-96a8-4a28-b7e4-a4250999105e.jpg",
  "prompt": "Fine grains of salt drift across the flats in a slow, low wind, streaming past the figure's feet. The figure's robe ripples. Light crawls down the face of the monolith as the sun rises millimeter by millimeter — a slow wash of coral replacing indigo. The figure tilts their head upward. Camera creeps forward almost imperceptibly. Monumental, spiritual, glacial."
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/v2.5-turbo/standard/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/e4ba3afb-2028-4b80-9685-5dfc3c506634/input/ba3214f2-96a8-4a28-b7e4-a4250999105e.jpg",
		"prompt": "Fine grains of salt drift across the flats in a slow, low wind, streaming past the figure's feet. The figure's robe ripples. Light crawls down the face of the monolith as the sun rises millimeter by millimeter — a slow wash of coral replacing indigo. The figure tilts their head upward. Camera creeps forward almost imperceptibly. Monumental, spiritual, glacial.",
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
| `image` | string | yes | URL of the image to be used for the video  |
| `prompt` | string | yes | Prompt  |
| `duration` | integer |  | The duration of the generated video in seconds one of: `5`, `10`; default `5` |

## Details

Kling V2.5 Turbo Standard image-to-video: fast, low-cost 5 or 10 second clips without audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `duration` | 5 / 10 | 5 | Output length in seconds. |

### Billing

$0.042 per output second.

| Output | Price |
|---|---|
| 5s (default) | $0.21 |
| 10s | $0.42 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera move, and light in order.

### Limits

- Clips are 5 or 10 seconds; no audio.

### Also on SandBase

Other V2.5 Turbo endpoints: [`kwaivgi/kling-video/v2.5-turbo/pro/image-to-video`](../pro/image-to-video.md), [`kwaivgi/kling-video/v2.5-turbo/pro/text-to-video`](../pro/text-to-video.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v2.5-turbo/standard/image-to-video.json`](../../../../../../catalog/models/kwaivgi/kling-video/v2.5-turbo/standard/image-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v2.5-turbo/standard/image-to-video
