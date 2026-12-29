# Sound Effects V3 API: pricing, parameters and code examples

`elevenlabs/sound-effects-v3` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fsound-effects-v3#inspect)

**Price:** variable (reference: $0.01) · **Modes:** async

ElevenLabs Sound Effects v3 generates sound effects and ambiences from a text description, 0.5 to 30 seconds long, with optional seamless looping.

## Pricing

- Depends on parameters (`params.duration_seconds`, `usage.duration`).

Formula: `(params.duration_seconds ?? usage.duration ?? 5.0) * 0.002`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fsound-effects-v3#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fsound-effects-v3#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/sound-effects-v3", "duration_seconds": 5, "text": "Spacious braam suitable for high-impact movie trailer moments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/sound-effects-v3', {'duration_seconds': 5, 'text': 'Spacious braam suitable for high-impact movie trailer moments'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/sound-effects-v3", {
  "duration_seconds": 5,
  "text": "Spacious braam suitable for high-impact movie trailer moments"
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
	result, err := c.Run(ctx, "elevenlabs/sound-effects-v3", sandbase.Params{
		"duration_seconds": 5,
		"text": "Spacious braam suitable for high-impact movie trailer moments",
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
| `loop` | boolean |  | Whether to create a sound effect that loops smoothly. default `false` |
| `text` | string | yes | The text describing the sound effect to generate.  |
| `duration_seconds` | number |  | Duration in seconds (0.5-30). If not set, the model picks a duration that fits the prompt. range 0.5–30 |
| `prompt_influence` | number |  | How closely to follow the prompt (0-1). Higher values mean less variation. default `0.3`; range 0–1 |

## Details

ElevenLabs Sound Effects v3 creates sound effects and ambiences from a description, 0.5–30 seconds long, optionally loopable.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Describe the sound, up to 450 characters. |
| `prompt_influence` | number 0–1 | 0.3 | How strictly to follow the description. |
| `duration_seconds` | number 0.5–30 | auto | Length in seconds; omit to let the model choose. |
| `loop` | boolean | false | Make the clip loop seamlessly. |

### Billing

$0.002 per second of audio. When `duration_seconds` is omitted, the quote assumes 5 seconds and the final charge uses the measured output length.

| Length | Price |
|---|---|
| 2s | $0.004 |
| 5s | $0.01 |
| 30s | $0.06 |

Failed runs are not charged.

### Prompting

- Be specific about source, space, and texture: “heavy wooden door creaks open in a stone hall”.

### Limits

- Up to 30 seconds.

---
Machine-readable: [`catalog/models/elevenlabs/sound-effects-v3.json`](../../../catalog/models/elevenlabs/sound-effects-v3.json) · Store page: https://www.sandbase.ai/model/elevenlabs/sound-effects-v3
