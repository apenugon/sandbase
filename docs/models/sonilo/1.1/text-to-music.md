# Sonilo 1.1 Text to Music API: pricing, parameters and code examples

`sonilo/1.1/text-to-music` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/sonilo.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Ftext-to-music#inspect)

**Price:** $0.0025–$1.5 per run in these examples (actual price may fall outside this range) · **Modes:** async

Sonilo 1.1 Text to Music generates an instrumental music track up to 10 minutes long from a text description of style, mood, and instruments.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=1 | 0.0025 |
| duration=90 | 0.225 |
| duration=600 | 1.5 |

Formula: `(params.duration ?? 90.0) * 0.0025`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sonilo%2F1.1%2Ftext-to-music#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sonilo%2F1.1%2Ftext-to-music#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/text-to-music", "duration": 30, "prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/text-to-music', {'duration': 30, 'prompt': 'A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sonilo/1.1/text-to-music", {
  "duration": 30,
  "prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication."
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
	result, err := c.Run(ctx, "sonilo/1.1/text-to-music", sandbase.Params{
		"duration": 30,
		"prompt": "A blend of R&B warmth, soul depth, neo-soul texture, gospel spirit, pop clarity, and jazz sophistication.",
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
| `prompt` | string | yes | Description of the music to generate: style, mood, instruments.  |
| `duration` | integer |  | Length of the track in seconds (1–600). Tracks shorter than 10 seconds are billed as 10 seconds. default `90`; range 1–600 |

## Details

Sonilo 1.1 Text to Music generates a music track up to 10 minutes from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Style, mood, instruments. |
| `duration` | integer 1–600 | 90 | Track length in seconds. |

### Billing

$0.0025 per second of requested duration.

| Length | Price |
|---|---|
| 5 s | $0.0125 |
| 90 s | $0.225 |
| 600 s | $1.50 |

Failed runs are not charged.

### Prompting

- List genre, mood, and lead instruments in one sentence.

### Also on SandBase

Related: [`sonilo/1.1/text-to-sound-effects`](text-to-sound-effects.md), [`sonilo/1.1/video-to-music`](video-to-music.md), [`sonilo/1.1/video-to-sound-effects`](video-to-sound-effects.md).

---
Machine-readable: [`catalog/models/sonilo/1.1/text-to-music.json`](../../../../catalog/models/sonilo/1.1/text-to-music.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/text-to-music
