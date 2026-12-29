# ElevenLabs Audio Isolation API: pricing, parameters and code examples

`elevenlabs/audio-isolation` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Faudio-isolation#inspect)

**Price:** variable (reference: $0.1) · **Modes:** async

ElevenLabs Audio Isolation removes background noise and music from an audio or video file and returns the clean speech track.

## Pricing

- Depends on parameters (`params.audio`, `params.video`).

Formula: `Math.ceil(media_duration(params.audio) ?? media_duration(params.video) ?? 3600.0) / 60.0 * 0.1`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Faudio-isolation#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Faudio-isolation#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/audio-isolation", "audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/audio-isolation', {'audio': 'https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/audio-isolation", {
  "audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3"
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
	result, err := c.Run(ctx, "elevenlabs/audio-isolation", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/e03ada18-3573-498d-99e6-5d385eced84d/input/64b96f9b-a580-4e8d-ab04-63fa843f2d89.mp3",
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
| `audio` | string |  | Audio file or URL to clean. Provide either `audio` or `video`.  |
| `video` | string |  | Video file or URL to extract clean speech from. Provide either `audio` or `video`.  |

## Details

ElevenLabs Audio Isolation strips background noise, music, and room sound from a recording and keeps the voice. It accepts an audio file or a video file.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL | — | Recording to clean. |
| `video` | video file or URL | — | Use instead of `audio` to clean the speech in a video. |

Provide one of `audio` or `video`. The output is an audio file.

### Billing

$0.10 per minute of input, billed per started second of the measured length.

| Audio | Price |
|---|---|
| 30 s | $0.05 |
| 5 min | $0.50 |
| 30 min | $3.00 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/audio-isolation.json`](../../../catalog/models/elevenlabs/audio-isolation.json) · Store page: https://www.sandbase.ai/model/elevenlabs/audio-isolation
