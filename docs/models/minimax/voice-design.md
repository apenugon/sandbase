# MiniMax Voice Design API: pricing, parameters and code examples

`minimax/voice-design` · audio model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/minimax-2.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fvoice-design#inspect)

**Price:** $3.03 per run in this example (actual price may vary) · **Modes:** async

MiniMax Voice Design by MiniMax creates a new reusable voice from a text description of its timbre, age, and style, and returns a spoken preview.

## Pricing

- Depends on parameters (`params.prompt`).

| parameters | USD |
|---|---|
| defaults | 3.03 |

Formula: `3.00 + Math.ceil(len(params.prompt ?? "") / 1000) * 0.03`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fvoice-design#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fvoice-design#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/voice-design", "prompt": "Bubbly and excitable female pop star interviewee, youthful, slightly breathless, and very enthusiastic"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/voice-design', {'prompt': 'Bubbly and excitable female pop star interviewee, youthful, slightly breathless, and very enthusiastic'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/voice-design", {
  "prompt": "Bubbly and excitable female pop star interviewee, youthful, slightly breathless, and very enthusiastic"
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
	result, err := c.Run(ctx, "minimax/voice-design", sandbase.Params{
		"prompt": "Bubbly and excitable female pop star interviewee, youthful, slightly breathless, and very enthusiastic",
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
| `prompt` | string | yes | Voice description prompt for generating a personalized voice  |
| `preview_text` | string |  | Text for audio preview. Limited to 500 characters. A fee of $30 per 1M characters will be charged for the generation of the preview audio.  |

## Details

Design a new reusable voice from a text description of its timbre, age, and style. The response includes the voice ID and a spoken preview.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Describe the voice: gender, age, timbre, accent, and mood. |
| `preview_text` | string | — | Sentence spoken in the new voice. |

### Billing

$3.00 per designed voice plus $0.03 per started 1,000 description characters.

| Request | Price |
|---|---|
| One voice | $3.00 |

Failed runs are not charged.

### Prompting

- Be concrete: “warm, low female voice in her 40s, slight British accent, calm”.

### Limits

- Use the returned voice ID as `voice_id` in MiniMax Speech.

### Also on SandBase

Related: [`minimax/speech/2.8/hd`](speech/2.8/hd.md), [`minimax/speech/2.8/turbo`](speech/2.8/turbo.md), [`minimax/voice-clone`](voice-clone.md).

---
Machine-readable: [`catalog/models/minimax/voice-design.json`](../../../catalog/models/minimax/voice-design.json) · Store page: https://www.sandbase.ai/model/minimax/voice-design
