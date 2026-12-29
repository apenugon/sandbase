# Kling 4.5 Preview Image to Video API: pricing, parameters and code examples

`kwaivgi/kling-video/v4.5-preview/image-to-video` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fv4.5-preview%2Fimage-to-video#inspect)

**Price:** $0.147–$8.865 per run in these examples (actual price may fall outside this range) · **Modes:** async

Kling 4.5 Preview Image to Video by Kuaishou animates a start image, optionally toward an end image, into a 3-45 second video at 480p or 1080p. It is an early-access preview of Kling 4.5 with stronger motion, camera control and prompt adherence than Kling 4.0.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="480p" | 0.147 |
| duration=3, resolution="1080p" | 0.591 |
| duration=10, resolution="480p" | 0.49 |
| duration=10, resolution="1080p" | 1.97 |
| duration=45, resolution="480p" | 2.205 |
| duration=45, resolution="1080p" | 8.865 |

Formula: `(params.duration ?? 10) * ((params.resolution ?? "1080p") == "480p" ? 0.049 : 0.197)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv4.5-preview%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv4.5-preview%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v4.5-preview/image-to-video", "end_image": "https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/2bbe1e2d-e4c5-45e1-a53f-094d56a67043.png", "image": "https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/05013823-2663-492d-93b1-87456f36d002.png", "prompt": "Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v4.5-preview/image-to-video', {'end_image': 'https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/2bbe1e2d-e4c5-45e1-a53f-094d56a67043.png', 'image': 'https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/05013823-2663-492d-93b1-87456f36d002.png', 'prompt': 'Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/v4.5-preview/image-to-video", {
  "end_image": "https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/2bbe1e2d-e4c5-45e1-a53f-094d56a67043.png",
  "image": "https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/05013823-2663-492d-93b1-87456f36d002.png",
  "prompt": "Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot."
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/v4.5-preview/image-to-video", sandbase.Params{
		"end_image": "https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/2bbe1e2d-e4c5-45e1-a53f-094d56a67043.png",
		"image": "https://static.sandbase.ai/examples/eaf9e478-16af-4f4a-8fff-f6ebd37b22b6/input/05013823-2663-492d-93b1-87456f36d002.png",
		"prompt": "Time-lapse of the seasons changing around a lone oak: the snow melts away, the meadow turns green and fills with wildflowers, and the bare branches burst into pink blossom. The camera holds a steady wide shot.",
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
| `image` | string | yes | First frame, as an image file or URL. Min 300x300 px, aspect ratio 0.4-2.5, up to 30 MB.  |
| `prompt` | string | yes | Describe subject, action, camera and light.  |
| `duration` | integer |  | Output length in seconds (3-45). default `10`; range 3–45 |
| `end_image` | string |  | Optional last frame, as an image file or URL.  |
| `resolution` | string |  | Output resolution. 480p is the lower-cost draft tier; a 480p result can be finished at 1080p with kwaivgi/kling-video/v4.5-preview/draft-to-video. one of: `480p`, `1080p`; default `"1080p"` |

## Details

Animate a first frame and optionally guide the ending with a last frame. Generate 3–45 seconds of video at 480p or 1080p.

### Fields

| Field | Type | SandBase default | Description |
|---|---|---|---|
| `prompt` | String, required | — | Describe what to include and what to avoid. Up to 52,000 English characters or 22,000 non-English characters. See below for mixed input. |
| `image` | Image file or URL, required | — | First frame. |
| `end_image` | Image file or URL, optional | — | Last frame. Requires a first frame. |
| `resolution` | String, optional | `1080p` | Choose `480p` for a draft or `1080p` for full resolution. |
| `duration` | Integer, optional | `10` | Length in seconds, from 3 to 45. This field takes precedence over any duration in the prompt. |

### Prompt length

The limit depends on the characters in your prompt.

- English only — up to 52,000 characters.
- Non-English only — up to 22,000 characters.
- Mixed input — let `E` count English characters and `N` count non-English characters. The full prompt must satisfy `E / 52000 + N / 22000 ≤ 1`.

For example, 26,000 English characters and 11,000 non-English characters together use the full allowance.

**Example prompt**

> The camera slowly moves closer as the mist lifts from the lake. Keep the horizon steady and avoid sudden cuts.

### Image requirements

Provide one first frame and optionally one last frame. Each image must be a JPG, JPEG or PNG file up to 30 MB. Width and height must each be at least 300 pixels. The width-to-height ratio must be between 2:5 and 5:2. The exact output dimensions can vary with the input image.

### Draft mode

Generate a `480p` draft. Within 14 days of successful generation, pass `outputs[0].draft_id` as `draft_id` to `kwaivgi/kling-video/v4.5-preview/draft-to-video` to render a 1080p version with the same duration and aspect ratio. The 1080p render is billed separately.

### Billing

Billed per output second: $0.049 at 480p (draft tier), $0.197 at 1080p.

| Output | Price |
|---|---|
| 10s, 1080p (default) | $1.97 |
| 10s, 480p | $0.49 |
| 5s, 1080p | $0.985 |
| 45s, 1080p | $8.865 |

Failed runs are not charged.

### Also on SandBase

Kling 4.5 Preview: [`kwaivgi/kling-video/v4.5-preview/text-to-video`](text-to-video.md), `kwaivgi/kling-video/v4.5-preview/image-to-video`, [`kwaivgi/kling-video/v4.5-preview/draft-to-video`](draft-to-video.md). Kling 4.0: [`kwaivgi/kling-video/v4/text-to-video`](../v4/text-to-video.md), [`kwaivgi/kling-video/v4/image-to-video`](../v4/image-to-video.md), [`kwaivgi/kling-video/v4/reference-to-video`](../v4/reference-to-video.md), [`kwaivgi/kling-video/v4/video-edit`](../v4/video-edit.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v4.5-preview/image-to-video.json`](../../../../../catalog/models/kwaivgi/kling-video/v4.5-preview/image-to-video.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v4.5-preview/image-to-video
