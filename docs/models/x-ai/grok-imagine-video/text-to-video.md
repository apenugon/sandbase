# Grok Imagine Video Text to Video API: pricing, parameters and code examples

`x-ai/grok-imagine-video/text-to-video` · video generation model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/xai.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=x-ai%2Fgrok-imagine-video%2Ftext-to-video#inspect)

**Price:** about $0.42 per call · **Modes:** async

Grok Imagine Video by xAI - generate cinematic videos from text descriptions with AI. Create high-quality video content with natural motion, camera control, and optional audio generation.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.42**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-imagine-video%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-imagine-video/text-to-video", "aspect_ratio": "16:9", "duration": 6, "prompt": "A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-imagine-video/text-to-video', {'aspect_ratio': '16:9', 'duration': 6, 'prompt': 'A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("x-ai/grok-imagine-video/text-to-video", {
  "aspect_ratio": "16:9",
  "duration": 6,
  "prompt": "A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in",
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
	result, err := c.Run(ctx, "x-ai/grok-imagine-video/text-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"duration": 6,
		"prompt": "A Swiss alphorn player with a grey beard in a red waistcoat plays a long wooden alphorn on a green alpine meadow at sunrise, cow bells ringing in the distance, the deep horn note echoing off the mountains, slow push-in",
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
| `prompt` | string | yes | Text description of the desired video.  |
| `duration` | integer |  | Video duration in seconds. default `6`; range 1–15 |
| `resolution` | string |  | Resolution of the output video. one of: `480p`, `720p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `4:3`, `3:2`, `1:1`, `2:3`, `3:4`, `9:16`; default `"16:9"` |

## Details

Grok Imagine Video turns a prompt into a 1–15 second clip with native audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 4,096 characters. |
| `resolution` | `480p` / `720p` | `720p` | Sets the per-second rate. |
| `duration` | integer 1–15 | 6 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `4:3` / `3:2` / `1:1` / `2:3` / `3:4` / `9:16` | `16:9` | Output frame shape. |

### Billing

On the SandBase API (`/v1/run`) you pay 65% of the prices below (35% off xAI's price). $0.05 per output second at 480p and $0.07 at 720p (default).

| Output | 480p | 720p |
|---|---|---|
| 6s (default) | $0.30 | $0.42 |
| 10s | $0.50 | $0.70 |
| 15s | $0.75 | $1.05 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound.

### All modes in one model

This page uses the SandBase API: `POST https://api.sandbase.ai/v1/run` with the fields above, and a SandBase response (`id`, then `outputs[].url` from `GET /v1/generations/{id}`). [Grok Imagine Video](/models/x-ai/grok-imagine-video) takes every input mode in one model, and also serves the xAI API at `https://api.sandbase.ai/grok/v1` (`model: grok-imagine-video`), which uses xAI's own request and response format.

---
Machine-readable: [`catalog/models/x-ai/grok-imagine-video/text-to-video.json`](../../../../catalog/models/x-ai/grok-imagine-video/text-to-video.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-imagine-video/text-to-video
