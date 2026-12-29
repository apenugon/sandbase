# ElevenLabs Dubbing API: pricing, parameters and code examples

`elevenlabs/dubbing` · video generation model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fdubbing#inspect)

**Price:** variable (reference: $0.6) · **Modes:** async

ElevenLabs Dubbing translates the speech in a video into another language while preserving each speaker's voice, timing, and background audio.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `Math.ceil((media_duration(params.video) ?? usage.duration ?? 60.0) / 60.0) * 0.6`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fdubbing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fdubbing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/dubbing", "target_lang": "es", "video": "https://static.sandbase.ai/examples/8f64921f-0d6e-4239-a36a-7419390685bc/input/2515467e-312a-4f21-a8e1-763533464bb3.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/dubbing', {'target_lang': 'es', 'video': 'https://static.sandbase.ai/examples/8f64921f-0d6e-4239-a36a-7419390685bc/input/2515467e-312a-4f21-a8e1-763533464bb3.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/dubbing", {
  "target_lang": "es",
  "video": "https://static.sandbase.ai/examples/8f64921f-0d6e-4239-a36a-7419390685bc/input/2515467e-312a-4f21-a8e1-763533464bb3.mp4"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "elevenlabs/dubbing", sandbase.Params{
		"target_lang": "es",
		"video": "https://static.sandbase.ai/examples/8f64921f-0d6e-4239-a36a-7419390685bc/input/2515467e-312a-4f21-a8e1-763533464bb3.mp4",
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
| `video` | string | yes | URL of the video file to dub (MP4 / MOV). The dubbed result is returned as a video.  |
| `source_lang` | string |  | Source language code. If not provided, will be auto-detected.  |
| `target_lang` | string | yes | Target language code for dubbing (ISO 639-1)  |
| `num_speakers` | integer |  | Number of speakers in the audio. If not provided, will be auto-detected. range 1–50 |
| `highest_resolution` | boolean |  | Whether to use the highest resolution for dubbing. default `true` |

## Details

ElevenLabs Dubbing translates the speech in a video into another language while keeping each speaker's voice, timing, and the background audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | Video to dub. |
| `source_lang` | string | — | Source language; omit to detect. |
| `num_speakers` | integer 1–50 | — | Speaker count; omit to detect. |
| `target_lang` | string, required | — | Language to dub into. |
| `highest_resolution` | boolean | true | Keep the source resolution. |

### Billing

$0.60 per started minute of video. The quote before submission assumes 1 minute; the final charge uses the measured length.

| Video | Price |
|---|---|
| 1 min | $0.60 |
| 5 min | $3.00 |
| 15 min | $9.00 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/dubbing.json`](../../../catalog/models/elevenlabs/dubbing.json) · Store page: https://www.sandbase.ai/model/elevenlabs/dubbing
