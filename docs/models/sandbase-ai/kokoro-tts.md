# Kokoro TTS American English API: pricing, parameters and code examples

`sandbase-ai/kokoro-tts` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sandbase-ai-2.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fkokoro-tts#inspect)

**Price:** $0.00232 per run in this example (actual price may vary) · **Modes:** async

Kokoro TTS American English is a lightweight, fast text-to-speech model that reads American English text with natural intonation using 20 preset voices and adjustable speed.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00232 |

Formula: `len(params.text ?? "") / 1000 * 0.02`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fkokoro-tts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fkokoro-tts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/kokoro-tts", "text": "The future belongs to those who believe in the beauty of their dreams. So, dream big, work hard, and make it happen!", "voice": "af_heart"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/kokoro-tts', {'text': 'The future belongs to those who believe in the beauty of their dreams. So, dream big, work hard, and make it happen!', 'voice': 'af_heart'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase-ai/kokoro-tts", {
  "text": "The future belongs to those who believe in the beauty of their dreams. So, dream big, work hard, and make it happen!",
  "voice": "af_heart"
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
	result, err := c.Run(ctx, "sandbase-ai/kokoro-tts", sandbase.Params{
		"text": "The future belongs to those who believe in the beauty of their dreams. So, dream big, work hard, and make it happen!",
		"voice": "af_heart",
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
| `text` | string | yes | The text to convert to speech.  |
| `speed` | number |  | Speed of the generated audio. 1.0 is normal speed. default `1`; range 0.1–5 |
| `voice` | string |  | Voice ID for the desired voice. one of: `af_heart`, `af_alloy`, `af_aoede`, `af_bella`, `af_jessica`, `af_kore`, `af_nicole`, `af_nova`, `af_river`, `af_sarah`, `af_sky`, `am_adam` …; default `"af_heart"` |

## Details

Kokoro TTS American English is a lightweight 82M-parameter model that reads American English text quickly with 20 preset voices and adjustable speed.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `voice` | string | `af_heart` | Preset voice (f = female, m = male). See the schema for supported values. |
| `speed` | number 0.1–5 | 1 | 0.1–5× speaking rate. |

### Billing

$0.02 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.004 |
| 1,000 characters | $0.02 |
| 5,000 characters | $0.10 |

Failed runs are not charged.

### Prompting

- Use punctuation to control pauses; spell out numbers for exact pronunciation.

### Also on SandBase

Related: [`sandbase-ai/kokoro-tts/british-english`](kokoro-tts/british-english.md), [`sandbase-ai/kokoro-tts/brazilian-portuguese`](kokoro-tts/brazilian-portuguese.md), [`sandbase-ai/kokoro-tts/french`](kokoro-tts/french.md), [`sandbase-ai/kokoro-tts/hindi`](kokoro-tts/hindi.md).

---
Machine-readable: [`catalog/models/sandbase-ai/kokoro-tts.json`](../../../catalog/models/sandbase-ai/kokoro-tts.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/kokoro-tts
