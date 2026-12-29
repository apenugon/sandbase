# Nemotron 3 Nano Omni Audio API: pricing, parameters and code examples

`nvidia/nemotron-3-nano-omni/audio` · audio model · NVIDIA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/nvidia.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nvidia%2Fnemotron-3-nano-omni%2Faudio#inspect)

**Price:** variable (reference: $0.01) · **Modes:** async

Nemotron 3 Nano Omni Audio by NVIDIA listens to up to 50 minutes of audio and answers an English prompt about it in text, for transcription, summarization, and question answering, with an optional reasoning mode.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.01**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nvidia%2Fnemotron-3-nano-omni%2Faudio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nvidia%2Fnemotron-3-nano-omni%2Faudio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvidia/nemotron-3-nano-omni/audio", "audio": "https://static.sandbase.ai/examples/1cf99969-e18a-4724-8430-7882f44c81b1/input/1f7e307e-a69a-4b1c-969a-3f692538e203.mp3", "prompt": "Summarize what the people in this conversation are talking about."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nvidia/nemotron-3-nano-omni/audio', {'audio': 'https://static.sandbase.ai/examples/1cf99969-e18a-4724-8430-7882f44c81b1/input/1f7e307e-a69a-4b1c-969a-3f692538e203.mp3', 'prompt': 'Summarize what the people in this conversation are talking about.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nvidia/nemotron-3-nano-omni/audio", {
  "audio": "https://static.sandbase.ai/examples/1cf99969-e18a-4724-8430-7882f44c81b1/input/1f7e307e-a69a-4b1c-969a-3f692538e203.mp3",
  "prompt": "Summarize what the people in this conversation are talking about."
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
	result, err := c.Run(ctx, "nvidia/nemotron-3-nano-omni/audio", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/1cf99969-e18a-4724-8430-7882f44c81b1/input/1f7e307e-a69a-4b1c-969a-3f692538e203.mp3",
		"prompt": "Summarize what the people in this conversation are talking about.",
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
| `audio` | string | yes | Audio file or URL to analyze. wav or mp3, up to 50 minutes.  |
| `prompt` | string | yes | Instruction or question about the audio (English only), e.g. transcribe, summarize, or answer a question.  |
| `reasoning_mode` | string |  | no_think returns a direct answer; think returns a reasoning trace followed by the answer. one of: `think`, `no_think`; default `"no_think"` |

## Details

Nemotron 3 Nano Omni Audio is NVIDIA's 30B-A3B open multimodal model applied to audio: it takes a wav or mp3 clip up to 50 minutes plus an English prompt and returns text, for transcription, summaries, and questions about the recording.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | wav or mp3, up to 50 minutes. |
| `prompt` | string, required | — | Instruction or question about the audio, in English. |
| `reasoning_mode` | `think` / `no_think` | `no_think` | `think` adds a reasoning trace before the answer. |

### Output

| Field | Notes |
|---|---|
| `text` | The answer. |
| `finish_reason` | `stop`, or `length` if the answer hit the output limit. |

### Billing

$0.01 per 1,000 tokens, input plus output, using the token counts the model reports. Audio takes about 800 input tokens per minute; output is capped at 1,024 tokens. The quote before the run assumes 800 tokens per minute of audio plus 1,024 output tokens.

| Request | Price |
|---|---|
| 30 s audio, short answer (≈400 + 100 tokens) | ≈ $0.005 |
| 2 min audio, detailed answer (≈1,550 + 570 tokens) | ≈ $0.021 |
| 10 min audio, 1,024-token answer | ≈ $0.09 |

Failed runs are not charged.

### Prompting

- Ask for one task per request, e.g. "Transcribe verbatim" or "List the action items".

---
Machine-readable: [`catalog/models/nvidia/nemotron-3-nano-omni/audio.json`](../../../../catalog/models/nvidia/nemotron-3-nano-omni/audio.json) · Store page: https://www.sandbase.ai/model/nvidia/nemotron-3-nano-omni/audio
