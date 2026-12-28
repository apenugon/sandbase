# MMAudio V2 Text to Audio API: pricing, parameters and code examples

`sandbase-ai/mmaudio-v2/text-to-audio` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/sandbase-ai-2.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fmmaudio-v2%2Ftext-to-audio#inspect)

**Price:** $0.001–$0.03 per run in these examples (actual price may fall outside this range) · **Modes:** async

MMAudio V2 generates sound effects and ambient audio from a text prompt, up to 30 seconds long. A negative prompt steers the result away from unwanted sounds.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=1 | 0.001 |
| duration=8 | 0.008 |
| duration=30 | 0.03 |

Formula: `(params.duration ?? 8.0) * 0.001`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fmmaudio-v2%2Ftext-to-audio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fmmaudio-v2%2Ftext-to-audio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/mmaudio-v2/text-to-audio", "prompt": "Indian holy music"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/mmaudio-v2/text-to-audio', {'prompt': 'Indian holy music'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase-ai/mmaudio-v2/text-to-audio", {
  "prompt": "Indian holy music"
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
	result, err := c.Run(ctx, "sandbase-ai/mmaudio-v2/text-to-audio", sandbase.Params{
		"prompt": "Indian holy music",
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
| `seed` | integer |  | Random seed for reproducible outputs (0–65535). Omit for a random seed. range 0–65535 |
| `prompt` | string | yes | The prompt to generate the audio for.  |
| `duration` | number |  | Length of the generated audio in seconds (1–30). default `8`; range 1–30 |
| `negative_prompt` | string |  | Sounds to avoid in the generated audio. default `""` |

## Details

MMAudio V2 generates sound effects and ambience from a text prompt, 1 to 30 seconds long.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Sound to generate. |
| `duration` | number 1–30 | 8 | Length in seconds; sets the price. |
| `negative_prompt` | string | empty | What to avoid. |
| `seed` | integer 0–65535 | random | Fix it to compare prompt changes. |

### Billing

$0.001 per second of generated audio.

| Length | Price |
|---|---|
| 8 s (default) | $0.008 |
| 30 s | $0.03 |

Failed runs are not charged.

### Prompting

- Describe the sound source and setting in a short phrase.

---
Machine-readable: [`catalog/models/sandbase-ai/mmaudio-v2/text-to-audio.json`](../../../../catalog/models/sandbase-ai/mmaudio-v2/text-to-audio.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/mmaudio-v2/text-to-audio
