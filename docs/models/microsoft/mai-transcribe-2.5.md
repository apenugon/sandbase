# MAI Transcribe 2.5 API: pricing, parameters and code examples

`microsoft/mai-transcribe-2.5` · audio model · Microsoft · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/microsoft.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=microsoft%2Fmai-transcribe-2.5#inspect)

**Price:** variable (reference: $0.001667) · **Modes:** sync

MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes audio in 65 languages with automatic language detection, mixed-language speech, and optional speaker labels.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `Math.ceil(usage.duration ?? ((output.duration_ms ?? -1.0) >= 0.0 ? output.duration_ms / 1000.0 : (media_duration(params.audio) ?? 60.0))) * 0.10 / 3600.0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-transcribe-2.5#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=microsoft%2Fmai-transcribe-2.5#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "microsoft/mai-transcribe-2.5", "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('microsoft/mai-transcribe-2.5', {'audio': 'https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("microsoft/mai-transcribe-2.5", {
  "audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3"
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
	result, err := c.Run(ctx, "microsoft/mai-transcribe-2.5", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/elevenlabs/scribe-v2/input_audio_0.mp3",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | URL of the audio file to transcribe (WAV, MP3, FLAC, or Ogg-Opus; up to 2 hours and 250 MB).  |
| `diarize` | boolean |  | Label which speaker said each part of the transcript. default `false` |
| `keywords` | array |  | Words or phrases to bias recognition toward, such as product names, people, or domain terms. Up to 10,000.  |
| `language` | string |  | ISO-639-1 language code. Omit to detect the language automatically.  |
| `timestamps` | string |  | Timing detail in the result: none, per segment, or per word (adds start and duration to every word). one of: `none`, `segment`, `word`; default `"none"` |
| `transcribe_style` | string |  | verbatim keeps filler words and false starts; clean removes them for readable text. one of: `verbatim`, `clean`; default `"verbatim"` |
| `profanity_filter_mode` | string |  | How profanity appears in the transcript: None keeps the words, Masked replaces them with asterisks, Removed drops them, Tags wraps them in profanity tags. Omit to use the model default (Masked). one of: `None`, `Masked`, `Removed`, `Tags` |

## Details

MAI Transcribe 2.5 is Microsoft's multilingual speech-to-text model. It transcribes 65 languages, detects the language automatically, handles speech that switches between languages, and can label speakers and time every word.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio URL, required | — | WAV, MP3, FLAC, or Ogg-Opus. Up to 2 hours and 250 MB. |
| `language` | string | — | ISO-639-1 code such as `en` or `zh`. Omit to detect. |
| `diarize` | boolean | false | Label who is speaking. |
| `timestamps` | `none`, `segment`, `word` | `none` | `word` adds start and duration to every word. |
| `transcribe_style` | `verbatim`, `clean` | `verbatim` | `clean` removes filler words and false starts. |
| `keywords` | array of strings | — | Terms to bias recognition toward, up to 10,000. |
| `profanity_filter_mode` | `None`, `Masked`, `Removed`, `Tags` | `Masked` | `None` keeps profanity as spoken. |

### Output

Each result has `text` (the full transcript), `duration_ms`, and `phrases`. A phrase has `text`, `offsetMilliseconds`, `durationMilliseconds`, `locale`, and `confidence`; `speaker` when `diarize` is on; and `words` when `timestamps` is `word`.

### OpenAI-compatible endpoint

`POST /v1/audio/transcriptions` accepts the OpenAI form: `file` (upload) or `file_url`, `model`, `language`, `response_format` (`json`, `text`, `verbose_json`, `diarized_json`), and `timestamp_granularities[]` (`word`, `segment`). Extra fields: `diarize`, `transcribe_style`, `keywords[]`, `profanity_filter_mode`. Azure options can also be nested as `provider={"options":{"azure":{"diarization":{"enabled":true},"profanityFilterMode":"None"}}}` or `provider_options={"azure":{...}}`; only `diarization.enabled` and `profanityFilterMode` are accepted there, and a value that conflicts with the top-level field returns 400.

```bash
curl https://api.sandbase.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -F model=microsoft/mai-transcribe-2.5 \
  -F file=@call.mp3 \
  -F response_format=verbose_json \
  -F "timestamp_granularities[]=word" \
  -F "timestamp_granularities[]=segment" \
  -F diarize=true
```

`verbose_json` returns `language`, `duration` (seconds), `segments` (`id`, `start`, `end`, `text`, plus `speaker` when diarized), and `words` (`word`, `start`, `end`). `diarized_json` labels speakers `A`, `B`, and so on. `srt`, `vtt`, and streaming are not supported.

Limits on this endpoint:

- `file` uploads are up to 100 MB. Send larger audio (up to 250 MB and 2 hours) with `file_url`.
- Uploaded audio is streamed to the model and not stored, so the run cannot be replayed later.
- `prompt` and `temperature` are accepted and ignored: MAI Transcribe has no prompt or temperature setting. Use `keywords[]` to steer recognition of names and terms.
- Only `microsoft/mai-transcribe-2.5` is available here.

On `/v1/run`, `audio` also accepts an inline `data:audio/...;base64,` URI up to 100 MB.

### Billing

$0.10 per hour of audio, billed per second (rounded up to the next second). The charge uses the audio length reported by the model.

| Audio | Price |
|---|---|
| 30 s | $0.000833 |
| 1 min | $0.001667 |
| 10 min | $0.01667 |
| 60 min | $0.10 |

Diarization, word timestamps, and keywords do not change the price. Failed runs are not charged.

### Also on SandBase

Related: [`elevenlabs/scribe-v2`](../elevenlabs/scribe-v2.md), [`microsoft/mai-image-2.7`](mai-image-2.7.md).

---
Machine-readable: [`catalog/models/microsoft/mai-transcribe-2.5.json`](../../../catalog/models/microsoft/mai-transcribe-2.5.json) · Store page: https://www.sandbase.ai/model/microsoft/mai-transcribe-2.5
