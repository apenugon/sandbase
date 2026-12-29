# ElevenLabs Forced Alignment API: pricing, parameters and code examples

`elevenlabs/forced-alignment` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fforced-alignment#inspect)

**Price:** variable (reference: $0.22) · **Modes:** async

ElevenLabs Forced Alignment matches a known transcript to an audio file and returns start and end timestamps for every word and character.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? 36000.0) / 3600.0)) * 0.22`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fforced-alignment#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fforced-alignment#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/forced-alignment", "audio": "https://static.sandbase.ai/examples/a44974a4-2ec8-42cf-9683-d70e450fc785/input/c808398f-94e7-4f6f-aa81-7ceef254913f.wav", "text": "老张的印刷铺开在巷子尽头。每天清晨，他先给铅字上油，再把新到的纸张整整齐齐地码在机器旁边。"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/forced-alignment', {'audio': 'https://static.sandbase.ai/examples/a44974a4-2ec8-42cf-9683-d70e450fc785/input/c808398f-94e7-4f6f-aa81-7ceef254913f.wav', 'text': '老张的印刷铺开在巷子尽头。每天清晨，他先给铅字上油，再把新到的纸张整整齐齐地码在机器旁边。'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/forced-alignment", {
  "audio": "https://static.sandbase.ai/examples/a44974a4-2ec8-42cf-9683-d70e450fc785/input/c808398f-94e7-4f6f-aa81-7ceef254913f.wav",
  "text": "老张的印刷铺开在巷子尽头。每天清晨，他先给铅字上油，再把新到的纸张整整齐齐地码在机器旁边。"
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
	result, err := c.Run(ctx, "elevenlabs/forced-alignment", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/a44974a4-2ec8-42cf-9683-d70e450fc785/input/c808398f-94e7-4f6f-aa81-7ceef254913f.wav",
		"text": "老张的印刷铺开在巷子尽头。每天清晨，他先给铅字上油，再把新到的纸张整整齐齐地码在机器旁边。",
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
| `text` | string | yes | Transcript of the audio to align.  |
| `audio` | string | yes | Audio file or URL to align. Up to 3 GB and 10 hours of audio.  |

## Details

ElevenLabs Forced Alignment takes an audio file and its transcript and returns when each word and character is spoken. Use it for subtitles, karaoke-style highlighting, and lip-sync timing when you already have the text.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Up to 3 GB and 10 hours. |
| `text` | string, required | — | Transcript to align with the audio. |

### Output

`words` (text, start, end, loss per word), `characters` (text, start, end per character) and the average `loss`.

### Billing

$0.22 per started hour of input audio, minimum 1 hour. The charge uses the measured audio length.

| Audio | Price |
|---|---|
| Up to 1 h | $0.22 |
| 2 h | $0.44 |
| 10 h | $2.20 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/elevenlabs/forced-alignment.json`](../../../catalog/models/elevenlabs/forced-alignment.json) · Store page: https://www.sandbase.ai/model/elevenlabs/forced-alignment
