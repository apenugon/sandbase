# Kling V3 Pro Image to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v3/pro/image-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fv3%2Fpro%2Fimage-to-video#inspect)

**Price:** $0.336–$1.344 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling V3 Pro Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-15 second 1080p video with optional native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`).

| parameters | USD |
|---|---|
| duration=3, generate_audio=false | 0.336 |
| duration=3, generate_audio=true | 0.504 |
| duration=4, generate_audio=false | 0.448 |
| duration=4, generate_audio=true | 0.672 |
| duration=5, generate_audio=false | 0.56 |
| duration=5, generate_audio=true | 0.84 |
| duration=6, generate_audio=false | 0.672 |
| duration=6, generate_audio=true | 1.008 |
| duration=7, generate_audio=false | 0.784 |
| duration=7, generate_audio=true | 1.176 |
| duration=8, generate_audio=false | 0.896 |
| duration=8, generate_audio=true | 1.344 |

Formula: `(params.generate_audio ?? true) ? (params.duration ?? 5) * 0.168 : (params.duration ?? 5) * 0.112`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv3%2Fpro%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv3%2Fpro%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v3/pro/image-to-video", "image": "https://static.sandbase.ai/examples/693095f2-433a-413c-b97b-f23038139990/input/94a9a2f1-a241-4046-b903-e16503691bc7.png", "prompt": "The craftsman slowly examines the bowl, turning it gently in his weathered hands. His eyes reflect years of wisdom. Subtle smile forms on his face. Dust particles drift in warm light. Breathing motion, blinking eyes."}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v3/pro/image-to-video', {'image': 'https://static.sandbase.ai/examples/693095f2-433a-413c-b97b-f23038139990/input/94a9a2f1-a241-4046-b903-e16503691bc7.png', 'prompt': 'The craftsman slowly examines the bowl, turning it gently in his weathered hands. His eyes reflect years of wisdom. Subtle smile forms on his face. Dust particles drift in warm light. Breathing motion, blinking eyes.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/v3/pro/image-to-video", {
  "image": "https://static.sandbase.ai/examples/693095f2-433a-413c-b97b-f23038139990/input/94a9a2f1-a241-4046-b903-e16503691bc7.png",
  "prompt": "The craftsman slowly examines the bowl, turning it gently in his weathered hands. His eyes reflect years of wisdom. Subtle smile forms on his face. Dust particles drift in warm light. Breathing motion, blinking eyes."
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/v3/pro/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/693095f2-433a-413c-b97b-f23038139990/input/94a9a2f1-a241-4046-b903-e16503691bc7.png",
		"prompt": "The craftsman slowly examines the bowl, turning it gently in his weathered hands. His eyes reflect years of wisdom. Subtle smile forms on his face. Dust particles drift in warm light. Breathing motion, blinking eyes.",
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
| `prompt` | string | yes | Text prompt for video generation. Either prompt or multi_prompt must be provided, but not both.  |
| `duration` | integer |  | The duration of the generated video in seconds one of: `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `end_image` | string |  | URL of the image to be used for the end of the video  |
| `shot_type` | string |  | The type of multi-shot video generation. 'intelligent' lets the model automatically determine shot structure. one of: `customize`, `intelligent`; default `"customize"` |
| `multi_prompt` | array |  | List of prompts for multi-shot video generation. If provided, divides the video into multiple shots.  |
| `generate_audio` | boolean |  | Whether to generate native audio for the video. Supports Chinese and English voice output. Other languages are automatically translated to English. For English speech, use lowercase letters; for acronyms or proper… default `true` |

## Details

Kling V3 Pro image-to-video: `image` anchors the first frame, `end_image` optionally the last, with native audio and multi-shot control.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `end_image` | image URL | — | Optional last frame. |
| `duration` | 3–15 | 5 | Output length in seconds. |
| `generate_audio` | boolean | true | Generate native audio with the clip. |
| `shot_type` | `customize` / `intelligent` | `customize` | `customize` follows your `multi_prompt` shot list; `intelligent` lets the model plan the cuts. |
| `multi_prompt` | object[] | — | Optional list of shots, each with its own prompt and duration. |

### Billing

You pay for output seconds: $0.168 with audio (the default) and $0.112 without.

| Output | With audio | Without audio |
|---|---|---|
| 3s | $0.504 | $0.336 |
| 5s (default) | $0.84 | $0.56 |
| 10s | $1.68 | $1.12 |
| 15s | $2.52 | $1.68 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera move, and light in order.
- For several shots, use `multi_prompt` with one entry per shot.

### Limits

- Clips are 3–15 seconds.

### Also on SandBase

Other Kling V3 Pro endpoints and tiers: [`kwaivgi/kling-video/v3/pro/text-to-video`](text-to-video.md), [`kwaivgi/kling-video/v3/pro/motion-control`](motion-control.md), [`kwaivgi/kling-video/v3/standard/image-to-video`](../standard/image-to-video.md), [`kwaivgi/kling-video/v3/4k/image-to-video`](../4k/image-to-video.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v3/pro/image-to-video.json`](../../../../../../catalog/models/kwaivgi/kling-video/v3/pro/image-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v3/pro/image-to-video
