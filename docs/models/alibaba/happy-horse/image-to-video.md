# Happy Horse Image to Video API: pricing, parameters and code examples

`alibaba/happy-horse/image-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappy-horse%2Fimage-to-video#inspect)

**Price:** $0.42–$1.92 per run in these examples (actual price may fall outside this range) · **Modes:** async

Alibaba's #1-ranked Happy Horse 1.0 generates stunning 1080p videos with synchronized native audio and multilingual lip-sync, transforming text prompts or images into cinematic, true-to-life motion content for next-generation AIGC creation.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="720p" | 0.42 |
| duration=3, resolution="1080p" | 0.72 |
| duration=4, resolution="720p" | 0.56 |
| duration=4, resolution="1080p" | 0.96 |
| duration=5, resolution="720p" | 0.7 |
| duration=5, resolution="1080p" | 1.2 |
| duration=6, resolution="720p" | 0.84 |
| duration=6, resolution="1080p" | 1.44 |
| duration=7, resolution="720p" | 0.98 |
| duration=7, resolution="1080p" | 1.68 |
| duration=8, resolution="720p" | 1.12 |
| duration=8, resolution="1080p" | 1.92 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "720p") == "1080p" ? 0.24 : 0.14)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappy-horse%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappy-horse%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happy-horse/image-to-video", "duration": 3, "image": "https://static.sandbase.ai/examples/7c2cda62-fedf-4b96-85d4-46f905309272/input/10329729-dbe9-455b-8a28-d97fb57cb0c5.png", "prompt": "The black cat slowly looks up", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happy-horse/image-to-video', {'duration': 3, 'image': 'https://static.sandbase.ai/examples/7c2cda62-fedf-4b96-85d4-46f905309272/input/10329729-dbe9-455b-8a28-d97fb57cb0c5.png', 'prompt': 'The black cat slowly looks up', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happy-horse/image-to-video", {
  "duration": 3,
  "image": "https://static.sandbase.ai/examples/7c2cda62-fedf-4b96-85d4-46f905309272/input/10329729-dbe9-455b-8a28-d97fb57cb0c5.png",
  "prompt": "The black cat slowly looks up",
  "resolution": "720p"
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
	result, err := c.Run(ctx, "alibaba/happy-horse/image-to-video", sandbase.Params{
		"duration": 3,
		"image": "https://static.sandbase.ai/examples/7c2cda62-fedf-4b96-85d4-46f905309272/input/10329729-dbe9-455b-8a28-d97fb57cb0c5.png",
		"prompt": "The black cat slowly looks up",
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
| `seed` | integer |  | Random seed for reproducible results. Set to -1 for random seed.  |
| `image` | string | yes | The URL of the source image to animate into a video.  |
| `prompt` | string |  | Optional text prompt to guide the video generation. default `"Bring the scene in the image to life."` |
| `duration` | integer |  | The duration of the generated video in seconds. one of: `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `resolution` | string |  | The resolution of the video to generate. one of: `720p`, `1080p`; default `"720p"` |

## Details

Happy Horse 1.0 image-to-video: animate a picture over 3–15 seconds. `prompt` is optional; without it the model brings the scene to life on its own.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `prompt` | string | `Bring the scene in the image to life.` | Optional direction for motion and camera. |
| `duration` | 3–15 | 5 | Output length in seconds. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds: $0.14 at 720p and $0.24 at 1080p, Alibaba's list price.

| Output | 720p | 1080p |
|---|---|---|
| 3s | $0.42 | $0.72 |
| 5s (default) | $0.70 | $1.20 |
| 10s | $1.40 | $2.40 |
| 15s | $2.10 | $3.60 |

Failed runs are not charged.

### Prompting

- Describe the motion and camera, not what is already in the picture.

### Limits

- 720p and 1080p only.

### Also on SandBase

Other Happy Horse endpoints: [`alibaba/happy-horse/text-to-video`](text-to-video.md), [`alibaba/happy-horse/reference-to-video`](reference-to-video.md), [`alibaba/happy-horse/video-edit`](video-edit.md), [`alibaba/happy-horse/1.1/image-to-video`](1.1/image-to-video.md) (newer).

---
Machine-readable: [`catalog/models/alibaba/happy-horse/image-to-video.json`](../../../../catalog/models/alibaba/happy-horse/image-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happy-horse/image-to-video
