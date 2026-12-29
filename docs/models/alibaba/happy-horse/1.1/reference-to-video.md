# Happy Horse 1.1 Reference to Video API: pricing, parameters and code examples

`alibaba/happy-horse/1.1/reference-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fhappy-horse%2F1.1%2Freference-to-video#inspect)

**Price:** $0.21–$1.44 per run in these examples (actual price may fall outside this range) · **Modes:** async

Happy Horse 1.1 by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement, and optional audio generation.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="480p" | 0.21 |
| duration=3, resolution="720p" | 0.42 |
| duration=3, resolution="1080p" | 0.54 |
| duration=4, resolution="480p" | 0.28 |
| duration=4, resolution="720p" | 0.56 |
| duration=4, resolution="1080p" | 0.72 |
| duration=5, resolution="480p" | 0.35 |
| duration=5, resolution="720p" | 0.7 |
| duration=5, resolution="1080p" | 0.9 |
| duration=6, resolution="480p" | 0.42 |
| duration=6, resolution="720p" | 0.84 |
| duration=6, resolution="1080p" | 1.08 |
| duration=7, resolution="480p" | 0.49 |
| duration=7, resolution="720p" | 0.98 |
| duration=7, resolution="1080p" | 1.26 |
| duration=8, resolution="480p" | 0.56 |
| duration=8, resolution="720p" | 1.12 |
| duration=8, resolution="1080p" | 1.44 |

Formula: `(params.resolution ?? "720p") == "1080p" ? (params.duration ?? 5) * 0.18 : (params.resolution ?? "720p") == "480p" ? (params.duration ?? 5) * 0.07 : (params.duration ?? 5) * 0.14`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappy-horse%2F1.1%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fhappy-horse%2F1.1%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/happy-horse/1.1/reference-to-video", "duration": 3, "images": ["https://static.sandbase.ai/examples/15f1d2b2-01e3-4f0d-a112-2cfb84ceafde/input/7d424001-95e4-46ed-a097-62db3b5f6022.jpg"], "prompt": "[Image 1] waves at the camera in a park", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/happy-horse/1.1/reference-to-video', {'duration': 3, 'images': ['https://static.sandbase.ai/examples/15f1d2b2-01e3-4f0d-a112-2cfb84ceafde/input/7d424001-95e4-46ed-a097-62db3b5f6022.jpg'], 'prompt': '[Image 1] waves at the camera in a park', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/happy-horse/1.1/reference-to-video", {
  "duration": 3,
  "images": [
    "https://static.sandbase.ai/examples/15f1d2b2-01e3-4f0d-a112-2cfb84ceafde/input/7d424001-95e4-46ed-a097-62db3b5f6022.jpg"
  ],
  "prompt": "[Image 1] waves at the camera in a park",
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
	result, err := c.Run(ctx, "alibaba/happy-horse/1.1/reference-to-video", sandbase.Params{
		"duration": 3,
		"images": []any{"https://static.sandbase.ai/examples/15f1d2b2-01e3-4f0d-a112-2cfb84ceafde/input/7d424001-95e4-46ed-a097-62db3b5f6022.jpg"},
		"prompt": "[Image 1] waves at the camera in a park",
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
| `seed` | integer |  | Random seed for reproducibility (0-2147483647).  |
| `images` | array | yes | Reference images for subject consistency (1-9 images). Formats: JPEG, JPG, PNG, WEBP. Shortest side must be at least 400 px (720P or higher recommended). Max 20 MB each.  |
| `prompt` | string | yes | Text prompt describing the desired video. Reference subjects from your images using ``character1``, ``character2``, ... up to ``character9`` (the order matches the order of ``image_urls``). Max 2500 characters.  |
| `duration` | integer |  | Output video duration in seconds (3-15). one of: `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14` …; default `5` |
| `resolution` | string |  | Output video resolution tier. one of: `480p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `5:4`, `1:1`, `4:5`, `3:4`, `2:3`, `9:16`; default `"16:9"` |

## Details

Cast subjects from reference images into a new Happy Horse 1.1 scene. Refer to each image by number in the prompt to keep its look while the scene plays out.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `images` | image URL[], required | — | Reference images, Image 1, Image 2, … |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `duration` | 3–15 | 5 | Output length in seconds. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `5:4` / `1:1` / `4:5` / `3:4` / `2:3` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds: $0.07 at 480p, $0.14 at 720p, and $0.18 at 1080p, Alibaba's list price.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 3s | $0.21 | $0.42 | $0.54 |
| 5s (default) | $0.35 | $0.70 | $0.90 |
| 10s | $0.70 | $1.40 | $1.80 |
| 15s | $1.05 | $2.10 | $2.70 |

Failed runs are not charged.

### Prompting

- Give each reference a role: “Image 1 is the rider, Image 2 is the horse”.
- Keep one clear subject per reference image.

### Limits

- Reference images only; reference videos are not accepted.

### Also on SandBase

Other Happy Horse endpoints: [`alibaba/happy-horse/1.1/text-to-video`](text-to-video.md), [`alibaba/happy-horse/1.1/image-to-video`](image-to-video.md), [`alibaba/happy-horse/video-edit`](../video-edit.md) (edit an existing clip).

---
Machine-readable: [`catalog/models/alibaba/happy-horse/1.1/reference-to-video.json`](../../../../../catalog/models/alibaba/happy-horse/1.1/reference-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/happy-horse/1.1/reference-to-video
