# Turbo V2.5 API: pricing, parameters and code examples

`elevenlabs/turbo-v2.5` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fturbo-v2.5#inspect)

**Price:** $0.1 per run in this example (actual price may vary) · **Modes:** async

Turbo V2.5 by ElevenLabs - convert text to natural-sounding speech with AI. Supports multiple voices, languages, emotions, and speaking styles for content creation and accessibility.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.1 |

Formula: `Math.max(1.0, Math.ceil(len(params.text ?? "") / 1000.0)) * 0.1`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fturbo-v2.5#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fturbo-v2.5#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/turbo-v2.5", "language_code": "de", "speed": 1.2, "stability": 0.3, "text": "Das gibt'\''s doch nicht! Drei gegen eins, die Uhr läuft ab, und sie holt sich den letzten Punkt! Was für ein Comeback! Die Halle bebt, das ist das Finale, das wir alle sehen wollten!", "voice": "Liam"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/turbo-v2.5', {'language_code': 'de', 'speed': 1.2, 'stability': 0.3, 'text': "Das gibt's doch nicht! Drei gegen eins, die Uhr läuft ab, und sie holt sich den letzten Punkt! Was für ein Comeback! Die Halle bebt, das ist das Finale, das wir alle sehen wollten!", 'voice': 'Liam'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/turbo-v2.5", {
  "language_code": "de",
  "speed": 1.2,
  "stability": 0.3,
  "text": "Das gibt's doch nicht! Drei gegen eins, die Uhr läuft ab, und sie holt sich den letzten Punkt! Was für ein Comeback! Die Halle bebt, das ist das Finale, das wir alle sehen wollten!",
  "voice": "Liam"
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
	result, err := c.Run(ctx, "elevenlabs/turbo-v2.5", sandbase.Params{
		"language_code": "de",
		"speed": 1.2,
		"stability": 0.3,
		"text": "Das gibt's doch nicht! Drei gegen eins, die Uhr läuft ab, und sie holt sich den letzten Punkt! Was für ein Comeback! Die Halle bebt, das ist das Finale, das wir alle sehen wollten!",
		"voice": "Liam",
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
| `text` | string |  | The text to convert to speech  |
| `speed` | number |  | Speech speed (0.7-1.2). Values below 1.0 slow down the speech, above 1.0 speed it up. Extreme values may affect quality. default `1`; range 0.7–1.2 |
| `voice` | string |  | The voice to use for speech generation default `"Rachel"` |
| `stability` | number |  | Voice stability (0-1) default `0.5`; range 0–1 |
| `language_code` | string |  | Language code (ISO 639-1) used to enforce a language for the model. one of: ``, `en`, `ja`, `zh`, `de`, `hi`, `fr`, `ko`, `pt`, `it`, `es`, `id` … |

## Details

Eleven Turbo v2.5: low-latency speech in 32 languages.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string | — | Text to speak. |
| `voice` | string | `Rachel` | Voice name or ID. |
| `language_code` | `` / `en` / `ja` / `zh` / `de` / `hi` / `fr` / `ko` / `pt` / `it` / `es` / `id` / `nl` / `tr` / `fil` / `pl` / `sv` / `bg` / `ro` / `ar` / `cs` / `el` / `fi` / `hr` / `ms` / `sk` / `da` / `ta` / `uk` / `ru` / `hu` / `no` / `vi` | — | Force a language. |
| `stability` | number 0–1 | 0.5 | Lower is more expressive; higher is more consistent. |
| `speed` | number 0.7–1.2 | 1 | Speaking rate. |

### Billing

$0.10 per started 1,000 characters, with a one-unit minimum.

| Text | Price |
|---|---|
| 200 characters | $0.10 |
| 1,000 characters | $0.10 |
| 2,500 characters | $0.30 |

Failed runs are not charged.

### Prompting

- Use punctuation and line breaks to shape pauses.

### Also on SandBase

Other ElevenLabs voices: [`elevenlabs/v4`](v4.md), [`elevenlabs/v4-turbo`](v4-turbo.md), [`elevenlabs/v3`](v3.md).

---
Machine-readable: [`catalog/models/elevenlabs/turbo-v2.5.json`](../../../catalog/models/elevenlabs/turbo-v2.5.json) · Store page: https://www.sandbase.ai/model/elevenlabs/turbo-v2.5
