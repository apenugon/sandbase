# Text To Dialogue API: pricing, parameters and code examples

`elevenlabs/text-to-dialogue` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Ftext-to-dialogue#inspect)

**Price:** variable (reference: $0.2) · **Modes:** async

ElevenLabs Text to Dialogue uses Eleven v3 to turn a list of lines into a multi-speaker conversation, with a separate voice for each line and inline audio tags for delivery.

## Pricing

- Depends on parameters (`params.inputs`).

Formula: `Math.max(1.0, Math.ceil(sum(map(params.inputs ?? [], len(#.text ?? ""))) / 1000.0)) * 0.2`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Ftext-to-dialogue#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Ftext-to-dialogue#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/text-to-dialogue", "inputs": [{"text": "[confident] やっと来たか。待ちくたびれたぞ。", "voice": "Daniel"}, {"text": "[laughs] 遅れたのは道に迷ったからじゃない。お前に勝つ準備をしていたんだ。", "voice": "Jessica"}, {"text": "[serious] なら、見せてみろ。この橋を渡れるのは一人だけだ。", "voice": "Daniel"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/text-to-dialogue', {'inputs': [{'text': '[confident] やっと来たか。待ちくたびれたぞ。', 'voice': 'Daniel'}, {'text': '[laughs] 遅れたのは道に迷ったからじゃない。お前に勝つ準備をしていたんだ。', 'voice': 'Jessica'}, {'text': '[serious] なら、見せてみろ。この橋を渡れるのは一人だけだ。', 'voice': 'Daniel'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/text-to-dialogue", {
  "inputs": [
    {
      "text": "[confident] やっと来たか。待ちくたびれたぞ。",
      "voice": "Daniel"
    },
    {
      "text": "[laughs] 遅れたのは道に迷ったからじゃない。お前に勝つ準備をしていたんだ。",
      "voice": "Jessica"
    },
    {
      "text": "[serious] なら、見せてみろ。この橋を渡れるのは一人だけだ。",
      "voice": "Daniel"
    }
  ]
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
	result, err := c.Run(ctx, "elevenlabs/text-to-dialogue", sandbase.Params{
		"inputs": []any{map[string]any{
			"text": "[confident] やっと来たか。待ちくたびれたぞ。",
			"voice": "Daniel",
		}, map[string]any{
			"text": "[laughs] 遅れたのは道に迷ったからじゃない。お前に勝つ準備をしていたんだ。",
			"voice": "Jessica",
		}, map[string]any{
			"text": "[serious] なら、見せてみろ。この橋を渡れるのは一人だけだ。",
			"voice": "Daniel",
		}},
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
| `inputs` | array |  | A list of dialogue inputs, each containing text and a voice ID which will be converted into speech.  |
| `stability` | number |  | Determines how stable the voice is and the randomness between each generation. Lower values introduce broader emotional range for the voice. Higher values can result in a monotonous voice with limited emotion. Must be… range 0–1 |
| `language_code` | string |  | Two-letter ISO 639-1 language code (for example `en`, `ja`, `zh`) used to enforce a language for the model. Leave empty to detect the language automatically.  |

## Details

ElevenLabs text-to-dialogue (Eleven v3): a multi-speaker conversation from a list of lines, each with its own voice and inline audio tags.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `inputs` | item[] | — | List of `{text, voice}` lines in speaking order. |
| `language_code` | string | — | Two-letter ISO 639-1 code such as `en` or `ja`; leave empty to auto-detect. |
| `stability` | number 0–1 | — | Lower is more expressive. |

### Billing

$0.20 per started 1,000 characters across all lines, with a one-unit minimum.

| Dialogue | Price |
|---|---|
| 500 characters | $0.20 |
| 1,000 characters | $0.20 |
| 3,000 characters | $0.60 |

Failed runs are not charged.

### Prompting

- Use audio tags like `[laughs]` inside lines for delivery.

### Also on SandBase

Related: [`elevenlabs/v3`](v3.md).

---
Machine-readable: [`catalog/models/elevenlabs/text-to-dialogue.json`](../../../catalog/models/elevenlabs/text-to-dialogue.json) · Store page: https://www.sandbase.ai/model/elevenlabs/text-to-dialogue
