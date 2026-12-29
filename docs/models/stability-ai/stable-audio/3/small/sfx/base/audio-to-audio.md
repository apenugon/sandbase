# Stable Audio 3 Small SFX Base Audio to Audio API: pricing, parameters and code examples

`stability-ai/stable-audio/3/small/sfx/base/audio-to-audio` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../../docs/platforms/stability-ai-2.md) · [Browse by type](../../../../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-to-audio#inspect)

**Price:** $0.0315 per call · **Modes:** async

Stable Audio 3 Small SFX Base by Stability AI transforms an existing clip into new sound effects and short sound design guided by a text prompt, with an adjustable noise level that sets how far it moves from the source. It runs the non-distilled base checkpoint (50 sampling steps), which is slower and costs more than the post-trained version.

## Pricing

- **$0.0315 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-to-audio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-to-audio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/3/small/sfx/base/audio-to-audio", "audio": "https://static.sandbase.ai/examples/85f7639f-b570-47ae-9dc7-2bf4ee3539ef/input/62ef50cb-8db3-4fe7-91c0-caec0ba736d1.wav", "duration": 10, "prompt": "Mechanical factory soundscape with metallic clanks and steam hisses"}'
```

**Python** ([sdk/python](../../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/3/small/sfx/base/audio-to-audio', {'audio': 'https://static.sandbase.ai/examples/85f7639f-b570-47ae-9dc7-2bf4ee3539ef/input/62ef50cb-8db3-4fe7-91c0-caec0ba736d1.wav', 'duration': 10, 'prompt': 'Mechanical factory soundscape with metallic clanks and steam hisses'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stability-ai/stable-audio/3/small/sfx/base/audio-to-audio", {
  "audio": "https://static.sandbase.ai/examples/85f7639f-b570-47ae-9dc7-2bf4ee3539ef/input/62ef50cb-8db3-4fe7-91c0-caec0ba736d1.wav",
  "duration": 10,
  "prompt": "Mechanical factory soundscape with metallic clanks and steam hisses"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "stability-ai/stable-audio/3/small/sfx/base/audio-to-audio", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/85f7639f-b570-47ae-9dc7-2bf4ee3539ef/input/62ef50cb-8db3-4fe7-91c0-caec0ba736d1.wav",
		"duration": 10,
		"prompt": "Mechanical factory soundscape with metallic clanks and steam hisses",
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
| `seed` | integer |  | Random seed for reproducible outputs.  |
| `audio` | string | yes | Source audio file or URL to transform.  |
| `prompt` | string | yes | Text description of how the source audio should be transformed.  |
| `duration` | integer |  | Length of the generated audio in seconds (1–120). default `30`; range 1–120 |
| `output_format` | string |  | Audio container format. one of: `mp3`, `wav`, `flac`, `ogg`, `opus`, `m4a`, `aac`; default `"mp3"` |
| `negative_prompt` | string |  | Qualities to avoid in the output. default `""` |
| `init_noise_level` | number |  | How much noise to add to the source audio (0–1). 1.0 replaces it entirely (pure generation); 0.1 stays close to the input. default `0.9`; range 0–1 |

## Details

Reworks a source clip into new sound effects and short sound design from a prompt, up to 120 s of output. It uses the non-distilled base checkpoint (50 sampling steps).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of how the source audio should be transformed. |
| `audio` | audio file or URL, required | — | Source audio file or URL to transform. |
| `init_noise_level` | number 0–1 | 0.9 | Edit strength: 1.0 ignores the source, 0.1 stays close to it. |
| `duration` | integer 1–120 | 30 | Length of the generated audio in seconds (1–120). |
| `output_format` | `mp3` / `wav` / `flac` / `ogg` / `opus` / `m4a` / `aac` | `mp3` | Output file format. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.0315 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.0315 |
| 10 tracks | $0.315 |

Failed runs are not charged.

### Prompting

- Describe the target style; lower `init_noise_level` (around 0.5) to keep more of the source rhythm and melody.

### Also on SandBase

Related: [`stability-ai/stable-audio/3/small/sfx/base/text-to-audio`](text-to-audio.md), [`stability-ai/stable-audio/3/small/sfx/base/audio-inpainting`](audio-inpainting.md), [`stability-ai/stable-audio/3/small/sfx/base/audio-outpainting`](audio-outpainting.md), [`stability-ai/stable-audio/3/small/sfx/audio-to-audio`](../audio-to-audio.md).

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-to-audio.json`](../../../../../../../../catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-to-audio.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/3/small/sfx/base/audio-to-audio
