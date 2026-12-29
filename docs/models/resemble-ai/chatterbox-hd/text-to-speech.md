# Chatterbox HD Text to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox-hd/text-to-speech` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/resemble-ai.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox-hd%2Ftext-to-speech#inspect)

**Price:** $0.00296 per run in this example (actual price may vary) · **Modes:** async

Chatterbox HD by Resemble AI generates expressive speech from text with nine preset voices or zero-shot voice cloning, an emotion exaggeration control, and optional 48 kHz output.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00296 |

Formula: `len(params.text ?? "") / 1000 * 0.04`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox-hd%2Ftext-to-speech#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox-hd%2Ftext-to-speech#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox-hd/text-to-speech", "reference_audio": "https://static.sandbase.ai/examples/5744a1e2-6300-4709-bcc0-233dc8659c56/input/e77346ec-7e70-4595-810a-512a2f34125c.mp3", "text": "My name is Maximus Decimus Meridius, commander of the Armies of the North."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox-hd/text-to-speech', {'reference_audio': 'https://static.sandbase.ai/examples/5744a1e2-6300-4709-bcc0-233dc8659c56/input/e77346ec-7e70-4595-810a-512a2f34125c.mp3', 'text': 'My name is Maximus Decimus Meridius, commander of the Armies of the North.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("resemble-ai/chatterbox-hd/text-to-speech", {
  "reference_audio": "https://static.sandbase.ai/examples/5744a1e2-6300-4709-bcc0-233dc8659c56/input/e77346ec-7e70-4595-810a-512a2f34125c.mp3",
  "text": "My name is Maximus Decimus Meridius, commander of the Armies of the North."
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
	result, err := c.Run(ctx, "resemble-ai/chatterbox-hd/text-to-speech", sandbase.Params{
		"reference_audio": "https://static.sandbase.ai/examples/5744a1e2-6300-4709-bcc0-233dc8659c56/input/e77346ec-7e70-4595-810a-512a2f34125c.mp3",
		"text": "My name is Maximus Decimus Meridius, commander of the Armies of the North.",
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
| `seed` | integer |  | Random seed for reproducible results. Omit for a random seed. range 0– |
| `text` | string | yes | Text to synthesize into speech.  |
| `voice` | string |  | Preset voice. Ignored when `reference_audio` is set; a random voice is used when neither is given. one of: `Aurora`, `Blade`, `Britney`, `Carl`, `Cliff`, `Richard`, `Rico`, `Siobhan`, `Vicky` |
| `exaggeration` | number |  | Emotion exaggeration. 0.5 is neutral; raise it for dramatic delivery. default `0.5`; range 0.25–2 |
| `high_quality` | boolean |  | Upscale the output audio to 48 kHz (slower). Otherwise the output is 24 kHz. default `false` |
| `reference_audio` | string |  | Voice sample as an audio file or URL for zero-shot voice cloning. Overrides `voice`.  |

## Details

Resemble AI Chatterbox HD speaks text with nine preset voices or a voice cloned from a reference clip, with emotion exaggeration and optional 48 kHz output.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | `Aurora` / `Blade` / `Britney` / `Carl` / `Cliff` / `Richard` / `Rico` / `Siobhan` / `Vicky` | — | Preset voice; random when neither `voice` nor `reference_audio` is set. |
| `reference_audio` | audio file or URL | — | Voice to clone; overrides `voice`. |
| `exaggeration` | number 0.25–2 | 0.5 | 0.5 is neutral; higher is more dramatic. |
| `high_quality` | boolean | false | 48 kHz output instead of 24 kHz; slower. |
| `seed` | integer ≥ 0 | — | Fix it to reproduce a result. |

### Billing

$0.04 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.008 |
| 1,000 characters | $0.04 |
| 5,000 characters | $0.20 |

Failed runs are not charged.

### Prompting

- For dramatic delivery raise `exaggeration` to about 0.7–1.0.

### Also on SandBase

Related: [`resemble-ai/chatterbox-hd/speech-to-speech`](speech-to-speech.md), [`resemble-ai/chatterbox/text-to-speech`](../chatterbox/text-to-speech.md).

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox-hd/text-to-speech.json`](../../../../catalog/models/resemble-ai/chatterbox-hd/text-to-speech.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox-hd/text-to-speech
