# Wan 2.7 Text to Video API: pricing, parameters and code examples

`alibaba/wan/2.7/text-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fwan%2F2.7%2Ftext-to-video#inspect)

**Price:** $0.2–$1.05 per run in these examples (actual price may fall outside this range) · **Modes:** async

Alibaba Wan 2.7 text-to-video model with cinematic visuals, native audio generation, and configurable duration and resolution.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=2, resolution="720p" | 0.2 |
| duration=2, resolution="1080p" | 0.3 |
| duration=3, resolution="720p" | 0.3 |
| duration=3, resolution="1080p" | 0.45 |
| duration=4, resolution="720p" | 0.4 |
| duration=4, resolution="1080p" | 0.6 |
| duration=5, resolution="720p" | 0.5 |
| duration=5, resolution="1080p" | 0.75 |
| duration=6, resolution="720p" | 0.6 |
| duration=6, resolution="1080p" | 0.9 |
| duration=7, resolution="720p" | 0.7 |
| duration=7, resolution="1080p" | 1.05 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "720p") == '1080p' ? 0.15 : 0.10)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.7%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.7%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/wan/2.7/text-to-video", "aspect_ratio": "9:16", "duration": 5, "prompt": "A Brazilian street dancer in a yellow t-shirt and white sneakers performs a lively samba step on a sunny Rio de Janeiro sidewalk with wavy black-and-white tiles, full body in frame, static camera, upbeat percussion", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/wan/2.7/text-to-video', {'aspect_ratio': '9:16', 'duration': 5, 'prompt': 'A Brazilian street dancer in a yellow t-shirt and white sneakers performs a lively samba step on a sunny Rio de Janeiro sidewalk with wavy black-and-white tiles, full body in frame, static camera, upbeat percussion', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/wan/2.7/text-to-video", {
  "aspect_ratio": "9:16",
  "duration": 5,
  "prompt": "A Brazilian street dancer in a yellow t-shirt and white sneakers performs a lively samba step on a sunny Rio de Janeiro sidewalk with wavy black-and-white tiles, full body in frame, static camera, upbeat percussion",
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
	result, err := c.Run(ctx, "alibaba/wan/2.7/text-to-video", sandbase.Params{
		"aspect_ratio": "9:16",
		"duration": 5,
		"prompt": "A Brazilian street dancer in a yellow t-shirt and white sneakers performs a lively samba step on a sunny Rio de Janeiro sidewalk with wavy black-and-white tiles, full body in frame, static camera, upbeat percussion",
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
| `seed` | integer |  | Random seed (0-2147483647) for reproducible results. Omit for a random seed.  |
| `audio` | string |  | The URL of an audio file to guide video generation.  |
| `prompt` | string | yes | The text prompt to generate a video from. default `"A young woman sitting by a rain-streaked window in a café, slowly turning to look at the camera with a gentle smile, warm interior lighting"` |
| `duration` | integer |  | The duration of the generated video in seconds. one of: `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13` …; default `5` |
| `resolution` | string |  | The resolution of the video to generate. one of: `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated video. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`; default `"16:9"` |

## Details

Write a scene and get back a 2–15 second clip with optional driving audio. Wan 2.7 improves motion smoothness and scene fidelity over 2.6 and keeps camera instructions more faithfully.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `duration` | 2–15 | 5 | Output length in seconds. |
| `audio` | audio URL | — | Optional WAV/MP3 URL that drives speech or rhythm in the clip. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` | `16:9` | Output frame shape. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds: $0.10 at 720p and $0.15 at 1080p, the same as Alibaba's list price.

| Output | 720p | 1080p |
|---|---|---|
| 2s | $0.20 | $0.30 |
| 5s (default) | $0.50 | $0.75 |
| 10s | $1.00 | $1.50 |
| 15s | $1.50 | $2.25 |

Failed runs are not charged.

### Prompting

- Describe the shot in order: subject, action, setting, camera move, light, and sound.
- Give camera timing explicitly, e.g. “holds for two seconds, then pushes in slowly”.
- Put spoken lines in quotes and say who speaks them.

> A young woman sits by a rain-streaked café window, slowly turns toward the camera and smiles; slow push-in, warm interior light, soft rain on the glass.

### Limits

- Text only; to start from your own picture use `alibaba/wan/2.7/image-to-video`.

### Also on SandBase

Other Wan 2.7 endpoints: [`alibaba/wan/2.7/image-to-video`](image-to-video.md), [`alibaba/wan/2.7/reference-to-video`](reference-to-video.md), [`alibaba/wan/2.7/video-edit`](video-edit.md), [`alibaba/wan/2.7/video-extend`](video-extend.md), [`alibaba/wan/3.0/video`](../3.0/video.md) (newer, up to 30s).

---
Machine-readable: [`catalog/models/alibaba/wan/2.7/text-to-video.json`](../../../../../catalog/models/alibaba/wan/2.7/text-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/wan/2.7/text-to-video
