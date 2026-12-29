# Mureka Speech API: pricing, parameters and code examples

`mureka/speech` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mureka.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fspeech#inspect)

**Price:** variable (reference: $0.04085) · **Modes:** async

Mureka Speech converts up to 500 characters of text into spoken audio with a built-in voice preset or a custom uploaded voice.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 30.0) / 60.0 * 0.0817`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fspeech#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fspeech#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/speech", "text": "Welcome to the studio. Today we will turn a simple idea into a finished song.", "voice": "Ethan"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/speech', {'text': 'Welcome to the studio. Today we will turn a simple idea into a finished song.', 'voice': 'Ethan'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/speech", {
  "text": "Welcome to the studio. Today we will turn a simple idea into a finished song.",
  "voice": "Ethan"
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
	result, err := c.Run(ctx, "mureka/speech", sandbase.Params{
		"text": "Welcome to the studio. Today we will turn a simple idea into a finished song.",
		"voice": "Ethan",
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
| `text` | string | yes | Text to synthesize, up to 500 characters.  |
| `voice` | string |  | Built-in voice preset. One of `voice` or `voice_id` is required; do not send both. one of: `Ethan`, `Victoria`, `Jake`, `Luna`, `Emma` |
| `voice_id` | string |  | Custom voice ID returned by `mureka/files/upload` with purpose `voice`. One of `voice` or `voice_id` is required; do not send both.  |

## Details

Mureka Speech reads up to 500 characters of text aloud with one of five built-in voices or a custom voice uploaded through `mureka/files/upload`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required, up to 500 chars | — | Text to speak. |
| `voice` | `Ethan` / `Victoria` / `Jake` / `Luna` / `Emma` | — | Built-in voice. Send `voice` or `voice_id` (one is required). |
| `voice_id` | string | — | From `mureka/files/upload` (purpose `voice`). Not with `voice`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.0817 per minute of generated audio, prorated by the second. The quote before submission assumes 30 seconds; the final charge uses the measured output length.

| Audio length | Price |
|---|---|
| 30 s | $0.04085 |
| 1 min | $0.0817 |

Failed runs are not charged.

### Prompting

- Pick `voice` for a preset or `voice_id` for your own voice; set only one.

### Also on SandBase

Related: [`mureka/podcast`](podcast.md), [`mureka/files/upload`](files/upload.md).

---
Machine-readable: [`catalog/models/mureka/speech.json`](../../../catalog/models/mureka/speech.json) · Store page: https://www.sandbase.ai/model/mureka/speech
