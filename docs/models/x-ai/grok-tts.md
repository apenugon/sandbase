# xAI Text to Speech API: pricing, parameters and code examples

`x-ai/grok-tts` · audio model · xAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xai.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=x-ai%2Fgrok-tts#inspect)

**Price:** $0.015 per run in this example (actual price may vary) · **Modes:** async

Grok Tts by xAI - convert text to natural-sounding speech with AI. Supports multiple voices, languages, emotions, and speaking styles for content creation and accessibility.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.015 |

Formula: `Math.max(1.0, Math.ceil(len(params.text ?? "") / 1000.0)) * 0.015`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-tts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=x-ai%2Fgrok-tts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "x-ai/grok-tts", "text": "Welcome to the North Gallery. The painting in front of you took eleven years to finish. Step a little closer and look at the light on the water. Can you see the tiny boat?", "voice": "eve"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('x-ai/grok-tts', {'text': 'Welcome to the North Gallery. The painting in front of you took eleven years to finish. Step a little closer and look at the light on the water. Can you see the tiny boat?', 'voice': 'eve'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("x-ai/grok-tts", {
  "text": "Welcome to the North Gallery. The painting in front of you took eleven years to finish. Step a little closer and look at the light on the water. Can you see the tiny boat?",
  "voice": "eve"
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
	result, err := c.Run(ctx, "x-ai/grok-tts", sandbase.Params{
		"text": "Welcome to the North Gallery. The painting in front of you took eleven years to finish. Step a little closer and look at the light on the water. Can you see the tiny boat?",
		"voice": "eve",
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
| `text` | string |  | The text to convert to speech. Maximum 15,000 characters. Supports speech tags for expressive delivery: inline tags like [laugh], [pause], [sigh] and wrapping tags like <whisper>text</whisper>, <slow>text</slow>.  |
| `voice` | string |  | The voice to use for speech synthesis. one of: `eve`, `ara`, `rex`, `sal`, `leo` |

## Details

xAI text-to-speech with five voices (Eve, Ara, Rex, Sal, Leo).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string | — | Text to speak. |
| `voice` | `eve` / `ara` / `rex` / `sal` / `leo` | — | Voice. |

### Billing

$0.015 per started 1,000 characters, with a one-unit minimum.

| Text | Price |
|---|---|
| 200 characters | $0.015 |
| 1,000 characters | $0.015 |
| 2,500 characters | $0.045 |

Failed runs are not charged.

---
Machine-readable: [`catalog/models/x-ai/grok-tts.json`](../../../catalog/models/x-ai/grok-tts.json) · Store page: https://www.sandbase.ai/model/x-ai/grok-tts
