# Chatterbox Speech to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox/speech-to-speech` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/resemble-ai.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox%2Fspeech-to-speech#inspect)

**Price:** variable (reference: $0.015) · **Modes:** async

Chatterbox Speech to Speech by Resemble AI converts a speech recording into another voice while keeping the words and timing, using a target voice sample.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) / 60.0 * 0.015`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox%2Fspeech-to-speech#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox%2Fspeech-to-speech#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox/speech-to-speech", "audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav", "reference_audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox/speech-to-speech', {'audio': 'https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav', 'reference_audio': 'https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("resemble-ai/chatterbox/speech-to-speech", {
  "audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav",
  "reference_audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav"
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
	result, err := c.Run(ctx, "resemble-ai/chatterbox/speech-to-speech", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/c54905ac-b705-4b4a-9ad5-427b8e1d1b6b.wav",
		"reference_audio": "https://static.sandbase.ai/examples/91552b14-c8c3-4b27-8377-266ede753ca6/input/5b846fa0-b2d0-4e0f-944d-bb29819e3cec.wav",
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
| `reference_audio` | string | yes | Target voice sample as an audio file or URL (required). The output takes this voice.  |

## Details

Resemble AI Chatterbox Speech to Speech re-voices a speech recording with the voice of a target sample, keeping the words and timing.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Speech to re-voice. |
| `reference_audio` | audio file or URL, required | — | Target voice sample; the output takes this voice. |

### Billing

$0.015 per minute of source audio, billed per started second of the measured length.

| Audio | Price |
|---|---|
| 30 s | $0.0075 |
| 1 min | $0.015 |
| 2 min 10 s | $0.0325 |

Failed runs are not charged.

### Also on SandBase

Related: [`resemble-ai/chatterbox-hd/speech-to-speech`](../chatterbox-hd/speech-to-speech.md), [`resemble-ai/chatterbox/text-to-speech`](text-to-speech.md).

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox/speech-to-speech.json`](../../../../catalog/models/resemble-ai/chatterbox/speech-to-speech.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox/speech-to-speech
