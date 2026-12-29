# Gemini Omni Flash 1.2 Reference to Video API: pricing, parameters and code examples

`google/gemini-omni-flash/1.2/reference-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/google.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-omni-flash%2F1.2%2Freference-to-video#inspect)

**Price:** $0.069–$3.15 per run in these examples (actual price may fall outside this range) · **Modes:** async

Gemini Omni Flash 1.2 Reference to Video by Google generates a clip with synchronized audio guided by up to ten reference images and up to three reference videos, keeping faces, products, and style consistent.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="360p" | 0.069 |
| duration=3, resolution="720p" | 0.21 |
| duration=3, resolution="1080p" | 0.315 |
| duration=3, resolution="4k" | 0.63 |
| duration=8, resolution="360p" | 0.184 |
| duration=8, resolution="720p" | 0.56 |
| duration=8, resolution="1080p" | 0.84 |
| duration=8, resolution="4k" | 1.68 |
| duration=15, resolution="360p" | 0.345 |
| duration=15, resolution="720p" | 1.05 |
| duration=15, resolution="1080p" | 1.575 |
| duration=15, resolution="4k" | 3.15 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "360p" ? 0.023 : (params.resolution ?? "720p") == "1080p" ? 0.105 : (params.resolution ?? "720p") == "4k" ? 0.21 : 0.07)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2F1.2%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2F1.2%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-flash/1.2/reference-to-video", "aspect_ratio": "9:16", "duration": 5, "images": ["https://static.sandbase.ai/examples/54e3ff46-b907-4a19-bc00-d42ac38804a4/input/1a4643a3-27e9-4bf0-b4eb-44f4e0b77ea8.jpg"], "prompt": "In the exact style of Image 1, a herd of bison wades across a wide river valley under snowy mountains while steam rises from their backs. Slow sideways camera move. Sound of splashing water and low grunts.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-omni-flash/1.2/reference-to-video', {'aspect_ratio': '9:16', 'duration': 5, 'images': ['https://static.sandbase.ai/examples/54e3ff46-b907-4a19-bc00-d42ac38804a4/input/1a4643a3-27e9-4bf0-b4eb-44f4e0b77ea8.jpg'], 'prompt': 'In the exact style of Image 1, a herd of bison wades across a wide river valley under snowy mountains while steam rises from their backs. Slow sideways camera move. Sound of splashing water and low grunts.', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/gemini-omni-flash/1.2/reference-to-video", {
  "aspect_ratio": "9:16",
  "duration": 5,
  "images": [
    "https://static.sandbase.ai/examples/54e3ff46-b907-4a19-bc00-d42ac38804a4/input/1a4643a3-27e9-4bf0-b4eb-44f4e0b77ea8.jpg"
  ],
  "prompt": "In the exact style of Image 1, a herd of bison wades across a wide river valley under snowy mountains while steam rises from their backs. Slow sideways camera move. Sound of splashing water and low grunts.",
  "resolution": "720p"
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
	result, err := c.Run(ctx, "google/gemini-omni-flash/1.2/reference-to-video", sandbase.Params{
		"aspect_ratio": "9:16",
		"duration": 5,
		"images": []any{"https://static.sandbase.ai/examples/54e3ff46-b907-4a19-bc00-d42ac38804a4/input/1a4643a3-27e9-4bf0-b4eb-44f4e0b77ea8.jpg"},
		"prompt": "In the exact style of Image 1, a herd of bison wades across a wide river valley under snowy mountains while steam rises from their backs. Slow sideways camera move. Sound of splashing water and low grunts.",
		"resolution": "720p",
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
| `images` | array |  | URLs of up to ten reference images to incorporate.  |
| `prompt` | string | yes | The text prompt describing the video. Reference media is sent in list order before the prompt.  |
| `videos` | array |  | URLs of up to three reference videos. Each video must be at most 15 seconds long.  |
| `duration` | integer |  | The duration of the generated video, in seconds. default `8`; range 3–15 |
| `resolution` | string |  | The resolution of the generated video. one of: `360p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated video. one of: `16:9`, `9:16`; default `"16:9"` |

## Details

Gemini Omni Flash 1.2 reference-to-video: up to 10 reference images and 3 reference videos keep characters, products, typography, and style consistent in a new clip with synchronized audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `images` | image URL[] (≤10) | — | Reference images, Image 1, Image 2, … |
| `videos` | video URL[] (≤3) | — | Reference clips, Video 1, Video 2, … Google recommends short motion clips of up to 3 seconds. |
| `resolution` | `360p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `duration` | integer 3–15 | 8 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |

### Billing

You pay for output seconds: $0.023 at 360p, $0.07 at 720p, $0.105 at 1080p, and $0.21 at 4K.

| Output | 360p | 720p | 1080p | 4k |
|---|---|---|---|---|
| 3s | $0.07 | $0.21 | $0.32 | $0.63 |
| 8s (default) | $0.18 | $0.56 | $0.84 | $1.68 |
| 10s | $0.23 | $0.70 | $1.05 | $2.10 |
| 15s | $0.34 | $1.05 | $1.57 | $3.15 |

Failed runs are not charged.

### Prompting

- Give each reference a role and refer to it by number.

### Limits

- Send at least one reference image or video.

### Also on SandBase

Other Gemini Omni Flash 1.2 endpoints: [`google/gemini-omni-flash/1.2/text-to-video`](text-to-video.md), [`google/gemini-omni-flash/1.2/image-to-video`](image-to-video.md), [`google/gemini-omni-flash/1.2/edit`](edit.md), [`google/gemini-omni-flash/1.1/reference-to-video`](../1.1/reference-to-video.md) (previous version).

---
Machine-readable: [`catalog/models/google/gemini-omni-flash/1.2/reference-to-video.json`](../../../../../catalog/models/google/gemini-omni-flash/1.2/reference-to-video.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-flash/1.2/reference-to-video
