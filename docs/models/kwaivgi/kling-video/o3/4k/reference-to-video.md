# Kling O3 4K Reference to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/o3/4k/reference-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fo3%2F4k%2Freference-to-video#inspect)

**Price:** $1.26–$3.36 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling O3 4K Reference to Video by Kuaishou generates a 3-15 second native 4K video that keeps characters and objects from reference images consistent with optional native audio.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=3 | 1.26 |
| duration=4 | 1.68 |
| duration=5 | 2.1 |
| duration=6 | 2.52 |
| duration=7 | 2.94 |
| duration=8 | 3.36 |

Formula: `(params.duration ?? 5) * 0.42`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fo3%2F4k%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fo3%2F4k%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/o3/4k/reference-to-video", "image": "https://static.sandbase.ai/examples/839ecdfa-6208-438f-9129-1e17498adde9/input/2cec874a-01f0-462f-ae5a-d77bf801590b.png", "prompt": "@Element1 and @Element2 enters the scene from two sides. Elephant starts to play with the ball"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/o3/4k/reference-to-video', {'image': 'https://static.sandbase.ai/examples/839ecdfa-6208-438f-9129-1e17498adde9/input/2cec874a-01f0-462f-ae5a-d77bf801590b.png', 'prompt': '@Element1 and @Element2 enters the scene from two sides. Elephant starts to play with the ball'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/o3/4k/reference-to-video", {
  "image": "https://static.sandbase.ai/examples/839ecdfa-6208-438f-9129-1e17498adde9/input/2cec874a-01f0-462f-ae5a-d77bf801590b.png",
  "prompt": "@Element1 and @Element2 enters the scene from two sides. Elephant starts to play with the ball"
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/o3/4k/reference-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/839ecdfa-6208-438f-9129-1e17498adde9/input/2cec874a-01f0-462f-ae5a-d77bf801590b.png",
		"prompt": "@Element1 and @Element2 enters the scene from two sides. Elephant starts to play with the ball",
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
| `image` | string | yes | Image to use as the first frame of the video.  |
| `images` | array |  | Additional reference image URLs. Together with `image`, at most 7 images are accepted; do not repeat `image` in this list.  |
| `prompt` | string | yes | Text prompt for video generation. Either prompt or multi_prompt must be provided, but not both.  |
| `duration` | integer |  | Video duration in seconds (3-15s). one of: `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `end_image` | string |  | Image to use as the last frame of the video.  |
| `shot_type` | string |  | The type of multi-shot video generation. 'intelligent' lets the model automatically determine shot structure. one of: `customize`, `intelligent`; default `"customize"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `9:16`, `1:1`; default `"16:9"` |
| `multi_prompt` | array |  | List of prompts for multi-shot video generation.  |
| `generate_audio` | boolean |  | Whether to generate native audio for the video. default `false` |

## Details

Kling O3 4K reference-to-video, native 4K output in one pass, without a separate upscale. A start frame plus up to 6 reference images keep characters, objects, and style consistent; refer to them as @Image1, @Image2 in the prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `image` | image URL, required | — | Start frame. JPEG, PNG, or WebP URL. |
| `images` | image URL[] (≤6) | — | Reference images, referred to as @Image1, @Image2, … in the prompt. |
| `end_image` | image URL | — | Optional last frame. |
| `duration` | 3–15 | 5 | Output length in seconds. |
| `generate_audio` | boolean | false | Generate native audio with the clip. |
| `multi_prompt` | object[] | — | Optional list of shots, each with its own prompt and duration. |
| `shot_type` | `customize` / `intelligent` | `customize` | `customize` follows your `multi_prompt` shot list; `intelligent` lets the model plan the cuts. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` | `16:9` | Output frame shape. |

### Billing

You pay $0.42 per output second, with or without audio.

| Output | Price |
|---|---|
| 3s | $1.26 |
| 5s (default) | $2.10 |
| 10s | $4.20 |
| 15s | $6.30 |

Failed runs are not charged.

### Prompting

- Name each reference in the prompt: “@Image1 walks into the room from @Image2”.
- Keep one clear subject per reference image.

### Limits

- Clips are 3–15 seconds.

### Also on SandBase

Other Kling O3 4K endpoints and tiers: [`kwaivgi/kling-video/o3/4k/text-to-video`](text-to-video.md), [`kwaivgi/kling-video/o3/4k/image-to-video`](image-to-video.md), [`kwaivgi/kling-video/o3/4k/edit`](edit.md), [`kwaivgi/kling-video/o3/4k/video-to-video`](video-to-video.md), [`kwaivgi/kling-video/o3/standard/reference-to-video`](../standard/reference-to-video.md), [`kwaivgi/kling-video/o3/pro/reference-to-video`](../pro/reference-to-video.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/o3/4k/reference-to-video.json`](../../../../../../catalog/models/kwaivgi/kling-video/o3/4k/reference-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/o3/4k/reference-to-video
