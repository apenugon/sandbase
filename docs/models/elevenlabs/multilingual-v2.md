# Multilingual V2 API: pricing, parameters and code examples

`elevenlabs/multilingual-v2` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fmultilingual-v2#inspect)

**Price:** $0.2 per run in this example (actual price may vary) · **Modes:** async

Eleven Multilingual v2 is ElevenLabs' stable, lifelike text-to-speech model for 29 languages. Choose a voice, set stability and speaking speed, and turn written text into narration.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.2 |

Formula: `Math.max(1.0, Math.ceil(len(params.text ?? "") / 1000.0)) * 0.2`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fmultilingual-v2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fmultilingual-v2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/multilingual-v2", "language_code": "pt", "speed": 1, "stability": 0.5, "text": "Olá, ouvintes! Bem-vindos ao Estação Órbita, o podcast de ficção científica em que cada episódio é uma nova história. Hoje: uma cidade inteira que vive dentro de um asteroide. Coloque os fones e venha com a gente.", "voice": "Will"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/multilingual-v2', {'language_code': 'pt', 'speed': 1, 'stability': 0.5, 'text': 'Olá, ouvintes! Bem-vindos ao Estação Órbita, o podcast de ficção científica em que cada episódio é uma nova história. Hoje: uma cidade inteira que vive dentro de um asteroide. Coloque os fones e venha com a gente.', 'voice': 'Will'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/multilingual-v2", {
  "language_code": "pt",
  "speed": 1,
  "stability": 0.5,
  "text": "Olá, ouvintes! Bem-vindos ao Estação Órbita, o podcast de ficção científica em que cada episódio é uma nova história. Hoje: uma cidade inteira que vive dentro de um asteroide. Coloque os fones e venha com a gente.",
  "voice": "Will"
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
	result, err := c.Run(ctx, "elevenlabs/multilingual-v2", sandbase.Params{
		"language_code": "pt",
		"speed": 1,
		"stability": 0.5,
		"text": "Olá, ouvintes! Bem-vindos ao Estação Órbita, o podcast de ficção científica em que cada episódio é uma nova história. Hoje: uma cidade inteira que vive dentro de um asteroide. Coloque os fones e venha com a gente.",
		"voice": "Will",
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

Eleven Multilingual v2: stable, lifelike speech in 29 languages.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string | — | Text to speak. |
| `voice` | string | `Rachel` | Voice name or ID. |
| `language_code` | `` / `en` / `ja` / `zh` / `de` / `hi` / `fr` / `ko` / `pt` / `it` / `es` / `id` / `nl` / `tr` / `fil` / `pl` / `sv` / `bg` / `ro` / `ar` / `cs` / `el` / `fi` / `hr` / `ms` / `sk` / `da` / `ta` / `uk` / `ru` | — | Force a language. |
| `stability` | number 0–1 | 0.5 | Lower is more expressive; higher is more consistent. |
| `speed` | number 0.7–1.2 | 1 | Speaking rate. |

### Billing

$0.20 per started 1,000 characters, with a one-unit minimum.

| Text | Price |
|---|---|
| 200 characters | $0.20 |
| 1,000 characters | $0.20 |
| 2,500 characters | $0.60 |

Failed runs are not charged.

### Prompting

- Use punctuation and line breaks to shape pauses.

### Also on SandBase

Other ElevenLabs voices: [`elevenlabs/v4`](v4.md), [`elevenlabs/v4-turbo`](v4-turbo.md), [`elevenlabs/v3`](v3.md).

---
Machine-readable: [`catalog/models/elevenlabs/multilingual-v2.json`](../../../catalog/models/elevenlabs/multilingual-v2.json) · Store page: https://www.sandbase.ai/model/elevenlabs/multilingual-v2
