# Chatterbox HD Speech to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox-hd/speech-to-speech` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/resemble-ai.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox-hd%2Fspeech-to-speech#inspect)

**Price:** variable (reference: $0.02) · **Modes:** async

Chatterbox HD Speech to Speech by Resemble AI converts a speech recording into one of nine preset voices or a voice from a sample, with optional 48 kHz output.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) / 60.0 * 0.02`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox-hd%2Fspeech-to-speech#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox-hd%2Fspeech-to-speech#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox-hd/speech-to-speech", "audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav", "reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox-hd/speech-to-speech', {'audio': 'https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav', 'reference_audio': 'https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("resemble-ai/chatterbox-hd/speech-to-speech", {
  "audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav",
  "reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav"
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
	result, err := c.Run(ctx, "resemble-ai/chatterbox-hd/speech-to-speech", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/5fb6e6a0-e664-4125-ad8b-22226237b968.wav",
		"reference_audio": "https://static.sandbase.ai/examples/3fa47a46-7f9e-421a-9047-e9f028f6392a/input/0228569a-2e7e-4eed-a4eb-a1a13778b043.wav",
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
| `audio` | string | yes | Source speech to convert, as an audio file or URL.  |
| `voice` | string |  | Preset target voice. Ignored when `reference_audio` is set; a random voice is used when neither is given. one of: `Aurora`, `Blade`, `Britney`, `Carl`, `Cliff`, `Richard`, `Rico`, `Siobhan`, `Vicky` |
| `high_quality` | boolean |  | Upscale the output audio to 48 kHz (slower). Otherwise the output is 24 kHz. default `false` |
| `reference_audio` | string |  | Target voice sample as an audio file or URL. Overrides `voice`.  |

## Details

Resemble AI Chatterbox HD Speech to Speech re-voices a speech recording with a preset voice or a target voice sample, with optional 48 kHz output.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Speech to re-voice. |
| `voice` | `Aurora` / `Blade` / `Britney` / `Carl` / `Cliff` / `Richard` / `Rico` / `Siobhan` / `Vicky` | — | Preset target voice; random when neither is set. |
| `reference_audio` | audio file or URL | — | Target voice sample; overrides `voice`. |
| `high_quality` | boolean | false | 48 kHz output instead of 24 kHz; slower. |

### Billing

$0.02 per minute of source audio, billed per started second of the measured length.

| Audio | Price |
|---|---|
| 30 s | $0.01 |
| 1 min | $0.02 |
| 2 min 10 s | $0.0433 |

Failed runs are not charged.

### Also on SandBase

Related: [`resemble-ai/chatterbox/speech-to-speech`](../chatterbox/speech-to-speech.md), [`resemble-ai/chatterbox-hd/text-to-speech`](text-to-speech.md).

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox-hd/speech-to-speech.json`](../../../../catalog/models/resemble-ai/chatterbox-hd/speech-to-speech.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox-hd/speech-to-speech
