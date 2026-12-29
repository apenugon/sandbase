# Kling O3 Pro Video Reference API: pricing, parameters and code examples

`kwaivgi/kling-video/o3/pro/video-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fo3%2Fpro%2Fvideo-to-video#inspect)

**Price:** $0.504–$1.344 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling O3 Pro Video Reference by Kuaishou generates a new 1080p shot that follows the style and camera motion of a reference video, optionally guided by reference images.

## Pricing

- Depends on parameters (`params.duration`, `usage.duration`).

| parameters | USD |
|---|---|
| duration=3 | 0.504 * |
| duration=4 | 0.672 * |
| duration=5 | 0.84 * |
| duration=6 | 1.008 * |
| duration=7 | 1.176 * |
| duration=8 | 1.344 * |

\* estimate: assumes output duration equals requested duration.

Formula: `(params.duration ?? Math.ceil(usage.duration ?? 5.0)) * 0.168`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fo3%2Fpro%2Fvideo-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fo3%2Fpro%2Fvideo-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/o3/pro/video-to-video", "prompt": "Integrate @Element1 in the scene. Style video should be following watercolor style of @Image1", "video": "https://static.sandbase.ai/examples/c271a607-41a7-4a7c-9f29-8adb9e8f2139/input/061abebf-7eb7-46c8-8cd6-61f071300ece.mp4"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/o3/pro/video-to-video', {'prompt': 'Integrate @Element1 in the scene. Style video should be following watercolor style of @Image1', 'video': 'https://static.sandbase.ai/examples/c271a607-41a7-4a7c-9f29-8adb9e8f2139/input/061abebf-7eb7-46c8-8cd6-61f071300ece.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/o3/pro/video-to-video", {
  "prompt": "Integrate @Element1 in the scene. Style video should be following watercolor style of @Image1",
  "video": "https://static.sandbase.ai/examples/c271a607-41a7-4a7c-9f29-8adb9e8f2139/input/061abebf-7eb7-46c8-8cd6-61f071300ece.mp4"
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/o3/pro/video-to-video", sandbase.Params{
		"prompt": "Integrate @Element1 in the scene. Style video should be following watercolor style of @Image1",
		"video": "https://static.sandbase.ai/examples/c271a607-41a7-4a7c-9f29-8adb9e8f2139/input/061abebf-7eb7-46c8-8cd6-61f071300ece.mp4",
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
| `video` | string | yes | Reference video URL. Only .mp4/.mov formats, 3-10s duration, 720-2160px resolution, max 200MB.  |
| `images` | array |  | Reference images for style/appearance. Reference in prompt as @Image1, @Image2, etc. Maximum 4 total (elements + reference images) when using video.  |
| `prompt` | string | yes | Text prompt for video generation. Reference video as @Video1.  |
| `duration` | integer |  | Video duration in seconds (3-15s for reference video). one of: `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` … |
| `shot_type` | string |  | The type of multi-shot video generation. default `"customize"` |
| `keep_audio` | boolean |  | Whether to keep the original audio from the reference video. default `true` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `9:16`, `1:1`; default `"16:9"` |

## Details

Kling O3 Pro video reference: generate new shots that follow the motion and camera language of a reference video, while the prompt and optional reference images set the new scene and look.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,500 characters. |
| `images` | image URL[] | — | Reference images, referred to as @Image1, @Image2, … in the prompt. |
| `video` | video URL, required | — | Reference video, @Video1 in the prompt. |
| `duration` | 3–15 | — | Output length; omit to match the reference. |
| `keep_audio` | boolean | true | Keep the source video's audio track. |
| `shot_type` | string | `customize` | `customize` follows your `multi_prompt` shot list; `intelligent` lets the model plan the cuts. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` | `16:9` | Output frame shape. |

### Billing

You pay $0.168 per output second. Without `duration` the output matches the reference length; the quote assumes 5 seconds.

| Output | Price |
|---|---|
| 3s | $0.504 |
| 5s | $0.84 |
| 10s | $1.68 |
| 15s | $2.52 |

Failed runs are not charged.

### Prompting

- Describe the new scene; the reference video supplies motion and camera.

### Limits

- Clips are 3–15 seconds.

### Also on SandBase

Other Kling O3 Pro endpoints and tiers: [`kwaivgi/kling-video/o3/pro/text-to-video`](text-to-video.md), [`kwaivgi/kling-video/o3/pro/image-to-video`](image-to-video.md), [`kwaivgi/kling-video/o3/pro/reference-to-video`](reference-to-video.md), [`kwaivgi/kling-video/o3/pro/edit`](edit.md), [`kwaivgi/kling-video/o3/standard/video-to-video`](../standard/video-to-video.md), [`kwaivgi/kling-video/o3/4k/video-to-video`](../4k/video-to-video.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/o3/pro/video-to-video.json`](../../../../../../catalog/models/kwaivgi/kling-video/o3/pro/video-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/o3/pro/video-to-video
