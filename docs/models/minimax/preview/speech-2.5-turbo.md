# MiniMax Speech 2.5 Turbo Preview API: pricing, parameters and code examples

`minimax/preview/speech-2.5-turbo` · audio model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/minimax-2.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fpreview%2Fspeech-2.5-turbo#inspect)

**Price:** $0.00342 per run in this example (actual price may vary) · **Modes:** async

MiniMax Speech 2.5 Turbo Preview converts text into natural, low-latency speech in 40 languages with system or cloned voices, emotion control, and pitch, speed, and volume adjustment.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.00342 |

Formula: `len(params.text ?? "") / 1000 * 0.06`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fpreview%2Fspeech-2.5-turbo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fpreview%2Fspeech-2.5-turbo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/preview/speech-2.5-turbo", "text": "Hello world! This is a test of the text-to-speech system.", "voice_id": "Wise_Woman"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/preview/speech-2.5-turbo', {'text': 'Hello world! This is a test of the text-to-speech system.', 'voice_id': 'Wise_Woman'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/preview/speech-2.5-turbo", {
  "text": "Hello world! This is a test of the text-to-speech system.",
  "voice_id": "Wise_Woman"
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
	result, err := c.Run(ctx, "minimax/preview/speech-2.5-turbo", sandbase.Params{
		"text": "Hello world! This is a test of the text-to-speech system.",
		"voice_id": "Wise_Woman",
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
| `text` | string | yes | Text to convert to speech (1-5000 characters). Use <#x#> between words to control pause duration (0.01-99.99s). default `"Hello, welcome to Sandbase"` |
| `pitch` | integer |  | Speech pitch. Range: -12 to 12, where 0 is normal pitch. default `0`; range -12–12 |
| `speed` | number |  | Speech speed. Range: 0.5-2.0, where 1.0 is normal speed. default `1`; range 0.5–2 |
| `format` | string |  | Format of generated sound. one of: `mp3`, `pcm`, `flac`; default `"mp3"` |
| `volume` | number |  | Speech volume. Range: 0.1-10.0, where 1.0 is normal volume. default `1`; range 0.1–10 |
| `bitrate` | integer |  | Bitrate of generated sound. one of: `32000`, `64000`, `128000`, `256000`; default `128000` |
| `channel` | integer |  | The number of channels. 1: mono, 2: stereo. one of: `1`, `2`; default `1` |
| `emotion` | string |  | The emotion of the generated speech. Omit it to let the model choose from the text. one of: `happy`, `sad`, `angry`, `fearful`, `disgusted`, `surprised`, `neutral` |
| `voice_id` | string | yes | Voice ID for speech synthesis. Use a predefined system voice or a custom cloned voice ID. default `"Wise_Woman"` |
| `sample_rate` | integer |  | Sample rate of generated sound. one of: `8000`, `16000`, `22050`, `24000`, `32000`, `44100`; default `32000` |
| `language_boost` | string |  | Enhance the ability to recognize specified languages and dialects. one of: `Persian`, `Filipino`, `Tamil`, `Chinese`, `Chinese,Yue`, `English`, `Arabic`, `Russian`, `Spanish`, `French`, `Portuguese`, `German` … |
| `english_normalization` | boolean |  | Improves performance in number-reading scenarios. default `false` |

## Details

MiniMax Speech 2.5 Turbo Preview: natural, low-latency speech in 40 languages with system or cloned voices, emotion control, and pitch, speed, and volume adjustment. Accepts up to 5,000 characters per request.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | `Hello, welcome to Sandbase` | Text to speak, up to 5,000 characters. |
| `voice_id` | string, required | `Wise_Woman` | System voice or a cloned voice ID from `minimax/voice-clone`. |
| `speed` | number 0.5–2 | 1 | 0.5–2× speaking rate. |
| `volume` | number 0.1–10 | 1 | Loudness multiplier. |
| `pitch` | integer -12–12 | 0 | Semitones, −12 to 12. |
| `emotion` | `happy` / `sad` / `angry` / `fearful` / `disgusted` / `surprised` / `neutral` | — | Delivery emotion; omit to let the model choose. |
| `english_normalization` | boolean | false | Improves performance in number-reading scenarios. |
| `sample_rate` | 8000 / 16000 / 22050 / 24000 / 32000 / 44100 | 32000 | Sample rate of generated sound. |
| `bitrate` | 32000 / 64000 / 128000 / 256000 | 128000 | Bitrate of generated sound. |
| `channel` | 1 / 2 | 1 | 1 = mono, 2 = stereo. |
| `format` | `mp3` / `pcm` / `flac` | `mp3` | Format of generated sound. |
| `language_boost` | string | — | Improve pronunciation for a specific language. See the schema for supported values. |

### Billing

$0.06 per 1,000 characters, billed per character.

| Text | Price |
|---|---|
| 200 characters | $0.012 |
| 1,000 characters | $0.06 |
| 5,000 characters | $0.30 |

Failed runs are not charged.

### Prompting

- Use punctuation for pauses; MiniMax also reads pause tags such as `<#0.5#>`.

### Also on SandBase

Related: [`minimax/speech/02-hd`](../speech/02-hd.md), [`minimax/speech/02-turbo`](../speech/02-turbo.md), [`minimax/preview/speech-2.5-hd`](speech-2.5-hd.md), [`minimax/speech/2.8/hd`](../speech/2.8/hd.md), [`minimax/speech/2.6/hd`](../speech/2.6/hd.md), [`minimax/speech/2.6/turbo`](../speech/2.6/turbo.md), [`minimax/voice-clone`](../voice-clone.md).

---
Machine-readable: [`catalog/models/minimax/preview/speech-2.5-turbo.json`](../../../../catalog/models/minimax/preview/speech-2.5-turbo.json) · Store page: https://www.sandbase.ai/model/minimax/preview/speech-2.5-turbo
