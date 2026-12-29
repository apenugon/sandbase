# Luma Ray 3.2 Text to Video API: pricing, parameters and code examples

`luma/ray/3.2/text-to-video` · video generation model · Luma · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/luma.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=luma%2Fray%2F3.2%2Ftext-to-video#inspect)

**Price:** $0.5–$4 per run in these examples (actual price may fall outside this range) · **Modes:** async

Luma Ray 3.2 Text to Video generates a 5 or 10 second clip from a text prompt at 540p, 720p, or 1080p, with an optional seamless loop or 16-bit HDR output for 5 second clips.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="540p" | 0.5 |
| duration=5, resolution="720p" | 1 |
| duration=5, resolution="1080p" | 2 |
| duration=10, resolution="540p" | 1 |
| duration=10, resolution="720p" | 2 |
| duration=10, resolution="1080p" | 4 |

Formula: `((params.duration ?? 5) == 10 ? 2 : 1) * ((params.resolution ?? "720p") == "1080p" ? 2.0 : (params.resolution ?? "720p") == "720p" ? 1.0 : 0.5)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=luma%2Fray%2F3.2%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=luma%2Fray%2F3.2%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "luma/ray/3.2/text-to-video", "aspect_ratio": "1:1", "duration": 5, "loop": true, "prompt": "Close-up of a crystal ball on a velvet cushion, a tiny galaxy swirling endlessly inside, faint sparks drifting upward, dark background", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('luma/ray/3.2/text-to-video', {'aspect_ratio': '1:1', 'duration': 5, 'loop': True, 'prompt': 'Close-up of a crystal ball on a velvet cushion, a tiny galaxy swirling endlessly inside, faint sparks drifting upward, dark background', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("luma/ray/3.2/text-to-video", {
  "aspect_ratio": "1:1",
  "duration": 5,
  "loop": true,
  "prompt": "Close-up of a crystal ball on a velvet cushion, a tiny galaxy swirling endlessly inside, faint sparks drifting upward, dark background",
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
	result, err := c.Run(ctx, "luma/ray/3.2/text-to-video", sandbase.Params{
		"aspect_ratio": "1:1",
		"duration": 5,
		"loop": true,
		"prompt": "Close-up of a crystal ball on a velvet cushion, a tiny galaxy swirling endlessly inside, faint sparks drifting upward, dark background",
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
| `hdr` | boolean |  | Generate an HDR-encoded MP4. Requires HDR access on the account and a resolution of 720p or 1080p; not supported with 10s or loop. default `false` |
| `loop` | boolean |  | Generate a seamless loop. Only valid for 5s, standard-dynamic-range generations without an end frame. default `false` |
| `prompt` | string | yes | Text prompt describing the video to generate.  |
| `duration` | integer |  | Duration of the generated video. one of: `5`, `10`; default `5` |
| `exr_export` | boolean |  | Also export an EXR file alongside the MP4. Requires hdr=true and HDR access. default `false` |
| `resolution` | string |  | Resolution of the generated video. Higher resolutions cost more. one of: `540p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |

## Details

Luma Ray 3.2 turns a prompt into a 5 or 10 second clip at 540p to 1080p, with optional HDR and looping.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 6,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `resolution` | `540p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `duration` | 5 / 10 | 5 | Output length in seconds. |
| `loop` | boolean | false | Make the clip loop. |
| `hdr` | boolean | false | 16-bit HDR output (720p and 1080p); doubles the price. |
| `exr_export` | boolean | false | Also export EXR frames with HDR; triples the price. |

### Billing

$0.50 per 5-second clip at 540p, $1.00 at 720p, $2.00 at 1080p; 10 seconds costs double.

| Output | 540p | 720p | 1080p |
|---|---|---|---|
| 5s (default) | $0.50 | $1.00 | $2.00 |
| 10s | $1.00 | $2.00 | $4.00 |

Failed runs are not charged.

### Prompting

- Describe the shot like a cinematographer: subject, motion, lens, and light.

### Limits

- Clips are 5 or 10 seconds.

### Also on SandBase

Related: [`luma/ray/3.2/image-to-video`](image-to-video.md).

---
Machine-readable: [`catalog/models/luma/ray/3.2/text-to-video.json`](../../../../../catalog/models/luma/ray/3.2/text-to-video.json) · Store page: https://www.sandbase.ai/model/luma/ray/3.2/text-to-video
