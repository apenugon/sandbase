# Canary Speech to Text Turbo API: pricing, parameters and code examples

`sandbase-ai/speech-to-text/turbo` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/sandbase-ai-2.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fspeech-to-text%2Fturbo#inspect)

**Price:** variable (reference: $0.048) · **Modes:** async

A faster variant of the NVIDIA Canary speech-to-text model for long recordings. It returns the transcript with built-in punctuation and capitalization.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.ceil(media_duration(params.audio) ?? 600.0) * 0.0008`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fspeech-to-text%2Fturbo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fspeech-to-text%2Fturbo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/speech-to-text/turbo", "audio": "https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/speech-to-text/turbo', {'audio': 'https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase-ai/speech-to-text/turbo", {
  "audio": "https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3"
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
	result, err := c.Run(ctx, "sandbase-ai/speech-to-text/turbo", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/76d25044-ff35-4ddc-b97b-f319a2374e25/input/3404ec9f-511c-4d80-9d6c-8944ac8f208c.mp3",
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
| `audio` | string | yes | Audio file or URL to transcribe. Long recordings are supported.  |
| `punctuation` | boolean |  | Whether to use Canary's built-in punctuation and capitalization. default `true` |

## Details

Faster NVIDIA Canary transcription for long recordings, with built-in punctuation and capitalization.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Recording to transcribe. |
| `punctuation` | boolean | true | Add punctuation and capitalization. |

### Output

| Field | Notes |
|---|---|
| `text` | Full transcript. |

### Billing

$0.0008 per second of input audio ($0.048 per minute), billed per started second of the measured length. If the length cannot be read, the quote assumes 10 minutes.

| Audio | Price |
|---|---|
| 1 min | $0.048 |
| 10 min | $0.48 |
| 30 min | $1.44 |

Failed runs are not charged.

### Also on SandBase

Related: [`sandbase-ai/speech-to-text`](../speech-to-text.md), [`openai/wizper`](../../openai/wizper.md).

---
Machine-readable: [`catalog/models/sandbase-ai/speech-to-text/turbo.json`](../../../../catalog/models/sandbase-ai/speech-to-text/turbo.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/speech-to-text/turbo
