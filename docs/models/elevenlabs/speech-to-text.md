# ElevenLabs Speech to Text API: pricing, parameters and code examples

`elevenlabs/speech-to-text` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fspeech-to-text#inspect)

**Price:** variable (reference: $0.03) · **Modes:** async

ElevenLabs Speech to Text (Scribe v1) transcribes audio with word timestamps, speaker labels, and tags for non-speech events such as laughter.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 36000.0) / 60.0 * 0.03`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fspeech-to-text#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fspeech-to-text#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/speech-to-text", "audio": "https://static.sandbase.ai/examples/bc240114-a285-4fea-b9e8-afe4fb2c9e21/input/26d74fa4-74b3-4fb1-8b11-f1cadc245fb8.mp3", "language_code": "eng"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/speech-to-text', {'audio': 'https://static.sandbase.ai/examples/bc240114-a285-4fea-b9e8-afe4fb2c9e21/input/26d74fa4-74b3-4fb1-8b11-f1cadc245fb8.mp3', 'language_code': 'eng'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/speech-to-text", {
  "audio": "https://static.sandbase.ai/examples/bc240114-a285-4fea-b9e8-afe4fb2c9e21/input/26d74fa4-74b3-4fb1-8b11-f1cadc245fb8.mp3",
  "language_code": "eng"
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
	result, err := c.Run(ctx, "elevenlabs/speech-to-text", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/bc240114-a285-4fea-b9e8-afe4fb2c9e21/input/26d74fa4-74b3-4fb1-8b11-f1cadc245fb8.mp3",
		"language_code": "eng",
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
| `audio` | string | yes | Audio or video file or URL to transcribe.  |
| `diarize` | boolean |  | Whether to annotate who is speaking. default `true` |
| `language_code` | string |  | Language code of the audio. Omit to detect automatically.  |
| `tag_audio_events` | boolean |  | Tag audio events like laughter, applause, etc. default `true` |

## Details

ElevenLabs Speech to Text (Scribe v1) transcribes speech with word-level timestamps, speaker labels, and tags for non-speech events. For the newer model see Scribe V2.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Audio or video to transcribe. |
| `tag_audio_events` | boolean | true | Mark laughter, music, and other events. |
| `diarize` | boolean | true | Label who is speaking. |
| `language_code` | string | — | Force a language; omit to detect. |

### Output

`text`, the detected `language_code`, and `words` with start/end times and speaker IDs.

### Billing

$0.03 per minute of input audio, billed per started second of the measured length.

| Audio | Price |
|---|---|
| 30 s | $0.015 |
| 10 min | $0.30 |
| 60 min | $1.80 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/speech-to-text.json`](../../../catalog/models/elevenlabs/speech-to-text.json) · Store page: https://www.sandbase.ai/model/elevenlabs/speech-to-text
