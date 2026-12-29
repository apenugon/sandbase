# Stable Audio 3 Small SFX Base Audio Outpainting API: pricing, parameters and code examples

`stability-ai/stable-audio/3/small/sfx/base/audio-outpainting` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../../docs/platforms/stability-ai-2.md) · [Browse by type](../../../../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-outpainting#inspect)

**Price:** $0.0337 per call · **Modes:** async

Stable Audio 3 Small SFX Base by Stability AI extends an existing clip with new audio before or after it, guided by a text prompt. It runs the non-distilled base checkpoint (50 sampling steps), which is slower and costs more than the post-trained version.

## Pricing

- **$0.0337 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-outpainting#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-outpainting#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/3/small/sfx/base/audio-outpainting", "audio": "https://static.sandbase.ai/examples/a725888e-3162-492b-89a2-4296a2a2a66b/input/62e3c56b-4484-466f-b375-063a38dd2475.wav", "extend_seconds_after": 10, "prompt": "The music fades into heavy rain and distant thunder"}'
```

**Python** ([sdk/python](../../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/3/small/sfx/base/audio-outpainting', {'audio': 'https://static.sandbase.ai/examples/a725888e-3162-492b-89a2-4296a2a2a66b/input/62e3c56b-4484-466f-b375-063a38dd2475.wav', 'extend_seconds_after': 10, 'prompt': 'The music fades into heavy rain and distant thunder'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stability-ai/stable-audio/3/small/sfx/base/audio-outpainting", {
  "audio": "https://static.sandbase.ai/examples/a725888e-3162-492b-89a2-4296a2a2a66b/input/62e3c56b-4484-466f-b375-063a38dd2475.wav",
  "extend_seconds_after": 10,
  "prompt": "The music fades into heavy rain and distant thunder"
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
	result, err := c.Run(ctx, "stability-ai/stable-audio/3/small/sfx/base/audio-outpainting", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/a725888e-3162-492b-89a2-4296a2a2a66b/input/62e3c56b-4484-466f-b375-063a38dd2475.wav",
		"extend_seconds_after": 10,
		"prompt": "The music fades into heavy rain and distant thunder",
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
| `audio` | string | yes | Source audio file or URL to extend.  |
| `prompt` | string | yes | Text description of the extension content.  |
| `output_format` | string |  | Audio container format. one of: `mp3`, `wav`, `flac`, `ogg`, `opus`, `m4a`, `aac`; default `"mp3"` |
| `negative_prompt` | string |  | Qualities to avoid in the output. default `""` |
| `extend_seconds_after` | number |  | Seconds of new audio to generate after the source audio (0–120). default `0`; range 0–120 |
| `extend_seconds_before` | number |  | Seconds of new audio to generate before the source audio (0–120). default `0`; range 0–120 |

## Details

Extends a source clip before and/or after it with new audio from a prompt (up to 120 s each side). It uses the non-distilled base checkpoint (50 sampling steps).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of the extension content. |
| `audio` | audio file or URL, required | — | Source audio file or URL to extend. |
| `extend_seconds_after` | number 0–120 | 0 | New audio appended after the source, in seconds. |
| `extend_seconds_before` | number 0–120 | 0 | New audio prepended before the source, in seconds. |
| `output_format` | `mp3` / `wav` / `flac` / `ogg` / `opus` / `m4a` / `aac` | `mp3` | Output file format. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.0337 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.0337 |
| 10 tracks | $0.337 |

Failed runs are not charged.

### Prompting

- Describe how the music or sound should continue; set at least one of `extend_seconds_after` / `extend_seconds_before` above 0.

### Also on SandBase

Related: [`stability-ai/stable-audio/3/small/sfx/base/text-to-audio`](text-to-audio.md), [`stability-ai/stable-audio/3/small/sfx/base/audio-to-audio`](audio-to-audio.md), [`stability-ai/stable-audio/3/small/sfx/base/audio-inpainting`](audio-inpainting.md), [`stability-ai/stable-audio/3/small/sfx/audio-outpainting`](../audio-outpainting.md).

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-outpainting.json`](../../../../../../../../catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-outpainting.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/3/small/sfx/base/audio-outpainting
