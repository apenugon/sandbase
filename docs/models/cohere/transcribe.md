# Cohere Transcribe API: pricing, parameters and code examples

`cohere/transcribe` · audio model · Cohere · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/cohere.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=cohere%2Ftranscribe#inspect)

**Price:** variable (reference: $0.004167) · **Modes:** async

Cohere Transcribe converts recorded speech in 14 languages into accurate text with optional punctuation and capitalization. It is built for search, analytics and automation over business audio such as calls and meetings.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) * 0.25 / 3600.0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=cohere%2Ftranscribe#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=cohere%2Ftranscribe#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cohere/transcribe", "audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cohere/transcribe', {'audio': 'https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("cohere/transcribe", {
  "audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3"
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
	result, err := c.Run(ctx, "cohere/transcribe", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/8f2fae53-004d-40a6-bda5-b3b63cef537d/input/78a3ce1d-29f7-4c60-a516-e8bd9dba5d02.mp3",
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
| `audio` | string | yes | Audio file or URL to transcribe. Supported formats: mp3, mp4, mpeg, mpga, m4a, wav, webm, ogg, flac.  |
| `language` | string |  | Language of the audio (ISO 639-1 code). one of: `en`, `fr`, `de`, `it`, `es`, `pt`, `el`, `nl`, `pl`, `zh`, `ja`, `ko` …; default `"en"` |
| `punctuation` | boolean |  | Whether to include punctuation and capitalization in the output. default `true` |

## Details

Cohere Transcribe turns recorded speech in 14 languages into clean text, ready for search, analytics and automation.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to transcribe (mp3, mp4, m4a, wav, webm, ogg, flac). |
| `language` | string | `en` | Spoken language of the recording. |
| `punctuation` | boolean | true | Add punctuation and capitalization. |

### Output

| Field | Notes |
|---|---|
| `text` | Full transcript. |

### Billing

$0.25 per hour of input audio ($0.004167 per minute), billed per started second of the measured audio length. If the length cannot be read, the quote assumes 10 minutes.

| Audio | Price |
|---|---|
| 1 min | $0.004167 |
| 10 min | $0.041667 |
| 60 min | $0.25 |

Failed runs are not charged.

### Also on SandBase

Related: [`openai/wizper`](../openai/wizper.md), [`elevenlabs/scribe-v2`](../elevenlabs/scribe-v2.md).

---
Machine-readable: [`catalog/models/cohere/transcribe.json`](../../../catalog/models/cohere/transcribe.json) · Store page: https://www.sandbase.ai/model/cohere/transcribe
