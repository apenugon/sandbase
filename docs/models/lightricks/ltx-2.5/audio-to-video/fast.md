# LTX 2.5 Audio to Video Fast API: pricing, parameters and code examples

`lightricks/ltx-2.5/audio-to-video/fast` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/lightricks.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lightricks%2Fltx-2.5%2Faudio-to-video%2Ffast#inspect)

**Price:** variable (reference: $2.6) · **Modes:** async

LTX 2.5 Audio to Video Fast by Lightricks generates a 1080p video driven by a 2 to 20 second audio clip, starting from an optional first-frame image and a prompt. It is the faster, lower-cost tier.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 20.0) * 0.13`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.5%2Faudio-to-video%2Ffast#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.5%2Faudio-to-video%2Ffast#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.5/audio-to-video/fast", "prompt": "A woman whispering to the microphone", "audio": "https://static.sandbase.ai/examples/lightricks/ltx-2.3-pro/audio-to-video/output_url_1.mp3"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.5/audio-to-video/fast', {'prompt': 'A woman whispering to the microphone', 'audio': 'https://static.sandbase.ai/examples/lightricks/ltx-2.3-pro/audio-to-video/output_url_1.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lightricks/ltx-2.5/audio-to-video/fast", {
  "prompt": "A woman whispering to the microphone",
  "audio": "https://static.sandbase.ai/examples/lightricks/ltx-2.3-pro/audio-to-video/output_url_1.mp3"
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
	result, err := c.Run(ctx, "lightricks/ltx-2.5/audio-to-video/fast", sandbase.Params{
		"prompt": "A woman whispering to the microphone",
		"audio": "https://static.sandbase.ai/examples/lightricks/ltx-2.3-pro/audio-to-video/output_url_1.mp3",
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
| `audio` | string | yes | Audio that drives the video, 2 to 20 seconds. The output video has the same length and keeps this audio.  |
| `image` | string |  | Optional first-frame image. Without it, the video is generated from the prompt.  |
| `prompt` | string | yes | Describe the scene and motion. With an image, describe how the image should be animated.  |
| `aspect_ratio` | string |  | Output aspect ratio. Omit to match the input media. one of: `16:9`, `9:16` |

## Details

Lightricks LTX 2.5 Audio to Video Fast turns a 2 to 20 second audio clip into a 1080p video of the same length that keeps the audio, guided by a prompt and an optional first-frame image. It is the faster, lower-cost tier; use Pro for higher visual quality.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Scene and motion. With an image, how the image should move. |
| `audio` | audio URL, required | — | 2 to 20 seconds. Sets the video length. |
| `image` | image URL | — | Optional first frame. |
| `aspect_ratio` | `16:9` / `9:16` | match input | Omit to follow the input image. |
### Billing
$0.13 per second of input audio (1080p output).
| Audio | Price |
|---|---|
| 5 s | $0.65 |
| 10 s | $1.30 |
| 20 s | $2.60 |
Failed runs are not charged.
### Prompting
- Describe who is speaking or singing and the setting; the audio drives lip and body motion.
- Pass an `image` to keep a specific character or scene.
### Also on SandBase
Related: [`lightricks/ltx-2.5/audio-to-video/pro`](pro.md), [`lightricks/ltx-2.3-pro/audio-to-video`](../../ltx-2.3-pro/audio-to-video.md), `lightricks/ltx-2.5/image-to-video/fast`.

---
Machine-readable: [`catalog/models/lightricks/ltx-2.5/audio-to-video/fast.json`](../../../../../catalog/models/lightricks/ltx-2.5/audio-to-video/fast.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.5/audio-to-video/fast
