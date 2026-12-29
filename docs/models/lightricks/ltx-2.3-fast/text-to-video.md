# LTX 2.3 Fast Text to Video API: pricing, parameters and code examples

`lightricks/ltx-2.3-fast/text-to-video` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lightricks.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lightricks%2Fltx-2.3-fast%2Ftext-to-video#inspect)

**Price:** $0.36–$3.84 per run in these examples (actual price may fall outside this range) · **Modes:** async

Ltx 2.3 Fast by Lightricks - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural motion, camera control, and optional audio generation.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=6, resolution="1080p" | 0.36 |
| duration=6, resolution="1440p" | 0.72 |
| duration=6, resolution="2160p" | 1.44 |
| duration=8, resolution="1080p" | 0.48 |
| duration=8, resolution="1440p" | 0.96 |
| duration=8, resolution="2160p" | 1.92 |
| duration=10, resolution="1080p" | 0.6 |
| duration=10, resolution="1440p" | 1.2 |
| duration=10, resolution="2160p" | 2.4 |
| duration=12, resolution="1080p" | 0.72 |
| duration=12, resolution="1440p" | 1.44 |
| duration=12, resolution="2160p" | 2.88 |
| duration=14, resolution="1080p" | 0.84 |
| duration=14, resolution="1440p" | 1.68 |
| duration=14, resolution="2160p" | 3.36 |
| duration=16, resolution="1080p" | 0.96 |
| duration=16, resolution="1440p" | 1.92 |
| duration=16, resolution="2160p" | 3.84 |

Formula: `(params.resolution ?? "1080p") == "2160p" ? (params.duration ?? 6) * 0.24 : (params.resolution ?? "1080p") == "1440p" ? (params.duration ?? 6) * 0.12 : (params.duration ?? 6) * 0.06`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.3-fast%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.3-fast%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.3-fast/text-to-video", "prompt": "Drone descent through the open oculus of a derelict Soviet-era radio telescope dish, spiraling downward into the rusted parabolic bowl where a lone botanist catalogs wildflowers growing through cracked concrete, her red jacket the only color against oxidized metal and grey sky, 24mm on a caged FPV drone, the descent creating a vertigo spiral, Tarkovsky Stalker zones of alien beauty reclaiming technology, science swallowed by nature"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.3-fast/text-to-video', {'prompt': 'Drone descent through the open oculus of a derelict Soviet-era radio telescope dish, spiraling downward into the rusted parabolic bowl where a lone botanist catalogs wildflowers growing through cracked concrete, her red jacket the only color against oxidized metal and grey sky, 24mm on a caged FPV drone, the descent creating a vertigo spiral, Tarkovsky Stalker zones of alien beauty reclaiming technology, science swallowed by nature'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lightricks/ltx-2.3-fast/text-to-video", {
  "prompt": "Drone descent through the open oculus of a derelict Soviet-era radio telescope dish, spiraling downward into the rusted parabolic bowl where a lone botanist catalogs wildflowers growing through cracked concrete, her red jacket the only color against oxidized metal and grey sky, 24mm on a caged FPV drone, the descent creating a vertigo spiral, Tarkovsky Stalker zones of alien beauty reclaiming technology, science swallowed by nature"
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
	result, err := c.Run(ctx, "lightricks/ltx-2.3-fast/text-to-video", sandbase.Params{
		"prompt": "Drone descent through the open oculus of a derelict Soviet-era radio telescope dish, spiraling downward into the rusted parabolic bowl where a lone botanist catalogs wildflowers growing through cracked concrete, her red jacket the only color against oxidized metal and grey sky, 24mm on a caged FPV drone, the descent creating a vertigo spiral, Tarkovsky Stalker zones of alien beauty reclaiming technology, science swallowed by nature",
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
| `prompt` | string | yes | The prompt to use for the generated video  |
| `duration` | integer |  | The duration of the generated video in seconds. The fast model supports 6-20 seconds. Note: Durations longer than 10 seconds (12, 14, 16, 18, 20) are only supported with 25 FPS and 1080p resolution. one of: `6`, `8`, `10`, `12`, `14`, `16`, `18`, `20`; default `6` |
| `resolution` | string |  | The resolution of the generated video one of: `1080p`, `1440p`, `2160p`; default `"1080p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `9:16`; default `"16:9"` |
| `generate_audio` | boolean |  | Whether to generate audio for the generated video default `true` |

## Details

LTX 2.3 Fast text to video: up to 20 second clips with native audio at 1080p, 1440p, or 4K (2160p).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |
| `resolution` | `1080p` / `1440p` / `2160p` | `1080p` | Sets the per-second rate. |
| `duration` | 6 / 8 / 10 / 12 / 14 / 16 / 18 / 20 | 6 | Output length in seconds. |
| `generate_audio` | boolean | true | Native audio. |

### Billing

You pay for output seconds: $0.06 at 1080p, $0.12 at 1440p, $0.24 at 2160p.

| Output | 1080p | 1440p | 2160p |
|---|---|---|---|
| 6s (default) | $0.36 | $0.72 | $1.44 |
| 10s | $0.60 | $1.20 | $2.40 |
| 20s | $1.20 | $2.40 | $4.80 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### Also on SandBase

Other LTX 2.3 endpoints: [`lightricks/ltx-2.3-pro/text-to-video`](../ltx-2.3-pro/text-to-video.md), [`lightricks/ltx-2.3-pro/image-to-video`](../ltx-2.3-pro/image-to-video.md), [`lightricks/ltx-2.3-pro/audio-to-video`](../ltx-2.3-pro/audio-to-video.md), [`lightricks/ltx-2.3-pro/retake`](../ltx-2.3-pro/retake.md).

---
Machine-readable: [`catalog/models/lightricks/ltx-2.3-fast/text-to-video.json`](../../../../catalog/models/lightricks/ltx-2.3-fast/text-to-video.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.3-fast/text-to-video
