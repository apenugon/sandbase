# Kling O3 Standard Text to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/o3/standard/text-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fo3%2Fstandard%2Ftext-to-video#inspect)

**Price:** $0.252–$0.896 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling O3 Standard Text to Video by Kuaishou turns a text prompt into a 3-15 second 720p video with optional native audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio`).

| parameters | USD |
|---|---|
| duration=3, generate_audio=false | 0.252 |
| duration=3, generate_audio=true | 0.336 |
| duration=4, generate_audio=false | 0.336 |
| duration=4, generate_audio=true | 0.448 |
| duration=5, generate_audio=false | 0.42 |
| duration=5, generate_audio=true | 0.56 |
| duration=6, generate_audio=false | 0.504 |
| duration=6, generate_audio=true | 0.672 |
| duration=7, generate_audio=false | 0.588 |
| duration=7, generate_audio=true | 0.784 |
| duration=8, generate_audio=false | 0.672 |
| duration=8, generate_audio=true | 0.896 |

Formula: `(params.generate_audio ?? false) ? (params.duration ?? 5) * 0.112 : (params.duration ?? 5) * 0.084`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fo3%2Fstandard%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fo3%2Fstandard%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/o3/standard/text-to-video", "prompt": "A mecha lands on the ground to save the city, and says \"I'\''m here\", in anime style"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/o3/standard/text-to-video', {'prompt': 'A mecha lands on the ground to save the city, and says "I\'m here", in anime style'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/o3/standard/text-to-video", {
  "prompt": "A mecha lands on the ground to save the city, and says \"I'm here\", in anime style"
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/o3/standard/text-to-video", sandbase.Params{
		"prompt": "A mecha lands on the ground to save the city, and says \"I'm here\", in anime style",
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
| `prompt` | string | yes | Text prompt for video generation. Required unless multi_prompt is provided.  |
| `duration` | integer |  | Video duration in seconds (3-15s). one of: `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `shot_type` | string |  | The type of multi-shot video generation. 'intelligent' lets the model automatically determine shot structure. one of: `customize`, `intelligent`; default `"customize"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `9:16`, `1:1`; default `"16:9"` |
| `multi_prompt` | array |  | List of prompts for multi-shot video generation.  |
| `generate_audio` | boolean |  | Whether to generate native audio for the video. default `false` |

## Details

Kling O3 Standard text-to-video, the cost-efficient O3 tier. Write a scene, optionally split into shots with `multi_prompt`, and get back a 3–15 second clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` | `16:9` | Output frame shape. |
| `duration` | 3–15 | 5 | Output length in seconds. |
| `generate_audio` | boolean | false | Generate native audio with the clip. |
| `multi_prompt` | object[] | — | Optional list of shots, each with its own prompt and duration. |
| `shot_type` | `customize` / `intelligent` | `customize` | `customize` follows your `multi_prompt` shot list; `intelligent` lets the model plan the cuts. |

### Billing

You pay for output seconds: $0.084 without audio and $0.112 with `generate_audio`.

| Output | Without audio | With audio |
|---|---|---|
| 3s | $0.252 | $0.336 |
| 5s (default) | $0.42 | $0.56 |
| 10s | $0.84 | $1.12 |
| 15s | $1.26 | $1.68 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera move, and light in order.
- For several shots, use `multi_prompt` with one entry per shot.

### Limits

- Clips are 3–15 seconds.

### Also on SandBase

Other Kling O3 Standard endpoints and tiers: [`kwaivgi/kling-video/o3/standard/image-to-video`](image-to-video.md), [`kwaivgi/kling-video/o3/standard/reference-to-video`](reference-to-video.md), [`kwaivgi/kling-video/o3/standard/edit`](edit.md), [`kwaivgi/kling-video/o3/standard/video-to-video`](video-to-video.md), [`kwaivgi/kling-video/o3/pro/text-to-video`](../pro/text-to-video.md), [`kwaivgi/kling-video/o3/4k/text-to-video`](../4k/text-to-video.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/o3/standard/text-to-video.json`](../../../../../../catalog/models/kwaivgi/kling-video/o3/standard/text-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/o3/standard/text-to-video
