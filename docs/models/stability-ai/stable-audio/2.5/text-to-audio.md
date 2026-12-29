# Stable Audio 2.5 Text to Audio API: pricing, parameters and code examples

`stability-ai/stable-audio/2.5/text-to-audio` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/stability-ai-2.md) · [Browse by type](../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F2.5%2Ftext-to-audio#inspect)

**Price:** $0.2 per call · **Modes:** async

Stable Audio 2.5 by Stability AI generates music, ambience and sound effects up to 190 seconds from a text prompt.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F2.5%2Ftext-to-audio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F2.5%2Ftext-to-audio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/2.5/text-to-audio", "duration": 30, "prompt": "A beautiful piano arpeggio grows into a grand orchestral climax"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/2.5/text-to-audio', {'duration': 30, 'prompt': 'A beautiful piano arpeggio grows into a grand orchestral climax'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stability-ai/stable-audio/2.5/text-to-audio", {
  "duration": 30,
  "prompt": "A beautiful piano arpeggio grows into a grand orchestral climax"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "stability-ai/stable-audio/2.5/text-to-audio", sandbase.Params{
		"duration": 30,
		"prompt": "A beautiful piano arpeggio grows into a grand orchestral climax",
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
| `seed` | integer |  | Random seed for reproducible outputs.  |
| `prompt` | string | yes | Text description of the audio to generate.  |
| `duration` | integer |  | Length of the generated audio in seconds (1–190). default `190`; range 1–190 |

## Details

Generates music, ambience, and sound effects up to 190 seconds from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of the audio to generate. |
| `duration` | integer 1–190 | 190 | Length of the generated audio in seconds (1–190). |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.20 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.20 |
| 10 tracks | $2.00 |

Failed runs are not charged.

### Prompting

- Name genre, instruments, tempo, and mood.

### Also on SandBase

Related: [`stability-ai/stable-audio/2.5/audio-to-audio`](audio-to-audio.md), [`stability-ai/stable-audio/2.5/inpaint`](inpaint.md), [`stability-ai/stable-audio/3/medium/text-to-audio`](../3/medium/text-to-audio.md).

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/2.5/text-to-audio.json`](../../../../../catalog/models/stability-ai/stable-audio/2.5/text-to-audio.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/2.5/text-to-audio
