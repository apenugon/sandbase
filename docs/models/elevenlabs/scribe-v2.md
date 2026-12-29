# Scribe V2 API: pricing, parameters and code examples

`elevenlabs/scribe-v2` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fscribe-v2#inspect)

**Price:** variable (reference: $0.008) · **Modes:** async

Scribe V2 is ElevenLabs's speech recognition model. Transcribe audio content with industry-leading accuracy across multiple languages and accents.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `(media_duration(params.audio) ?? 60.0) / 60.0 * 0.008`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fscribe-v2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fscribe-v2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/scribe-v2", "audio": "https://static.sandbase.ai/examples/5ca39c94-fdd8-4320-b916-66282d2b3ac1/input/ace89b63-3479-49a1-a1c9-caa2c0fc87a9.wav", "diarize": false}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/scribe-v2', {'audio': 'https://static.sandbase.ai/examples/5ca39c94-fdd8-4320-b916-66282d2b3ac1/input/ace89b63-3479-49a1-a1c9-caa2c0fc87a9.wav', 'diarize': False})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/scribe-v2", {
  "audio": "https://static.sandbase.ai/examples/5ca39c94-fdd8-4320-b916-66282d2b3ac1/input/ace89b63-3479-49a1-a1c9-caa2c0fc87a9.wav",
  "diarize": false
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
	result, err := c.Run(ctx, "elevenlabs/scribe-v2", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/5ca39c94-fdd8-4320-b916-66282d2b3ac1/input/ace89b63-3479-49a1-a1c9-caa2c0fc87a9.wav",
		"diarize": false,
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
| `audio` | string |  | URL of the audio file to transcribe  |
| `diarize` | boolean |  | Whether to annotate who is speaking default `true` |
| `language_code` | string |  | Language code of the audio  |
| `tag_audio_events` | boolean |  | Tag audio events like laughter, applause, etc. default `true` |

## Details

ElevenLabs Scribe v2 transcribes speech in 90+ languages with speaker diarization and tags for non-speech audio events.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio URL | — | Audio or video URL. |
| `tag_audio_events` | boolean | true | Mark laughter, music, and other events. |
| `diarize` | boolean | true | Label who is speaking. |
| `language_code` | string | — | Force a language; omit to detect. |

### Billing

$0.008 per minute of audio, billed by the second. The quote before submission assumes 1 minute; the final charge uses the measured length.

| Audio | Price |
|---|---|
| 1 min | $0.008 |
| 10 min | $0.08 |
| 60 min | $0.48 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/scribe-v2.json`](../../../catalog/models/elevenlabs/scribe-v2.json) · Store page: https://www.sandbase.ai/model/elevenlabs/scribe-v2
