# Sonilo 1.1 Text to Sound Effects API: pricing, parameters and code examples

`sonilo/1.1/text-to-sound-effects` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/sonilo.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Ftext-to-sound-effects#inspect)

**Price:** $0.0018–$0.324 per run in these examples (actual price may fall outside this range) · **Modes:** async

Sonilo 1.1 Text to Sound Effects generates a sound effect or ambience from 0.5 to 180 seconds long from a text description, in AAC, MP3, WAV, or FLAC.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=0.5 | 0.0018 |
| duration=8 | 0.0144 |
| duration=180 | 0.324 |

Formula: `Math.ceil(params.duration ?? 8.0) * 0.0018`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sonilo%2F1.1%2Ftext-to-sound-effects#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sonilo%2F1.1%2Ftext-to-sound-effects#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/text-to-sound-effects", "prompt": "Heavy rain on a tin roof with distant rolling thunder"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/text-to-sound-effects', {'prompt': 'Heavy rain on a tin roof with distant rolling thunder'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sonilo/1.1/text-to-sound-effects", {
  "prompt": "Heavy rain on a tin roof with distant rolling thunder"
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
	result, err := c.Run(ctx, "sonilo/1.1/text-to-sound-effects", sandbase.Params{
		"prompt": "Heavy rain on a tin roof with distant rolling thunder",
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
| `prompt` | string | yes | Describe the sound you want to create.  |
| `duration` | number |  | Length of the audio in seconds (0.5–180). default `8`; range 0.5–180 |
| `output_format` | string |  | Audio file format. one of: `wav`, `mp3`, `aac`, `flac`; default `"aac"` |

## Details

Sonilo 1.1 Text to Sound Effects generates a sound effect or ambience from 0.5 to 180 seconds from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | The sound, its source, and the space it is in. |
| `duration` | number 0.5–180 | 8 | Length in seconds. |
| `output_format` | `wav` / `mp3` / `aac` / `flac` | `aac` | Output file format. |

### Billing

$0.0018 per started second of requested duration.

| Length | Price |
|---|---|
| 8 s | $0.0144 |
| 30 s | $0.054 |
| 180 s | $0.324 |

Failed runs are not charged.

### Prompting

- Name the source and the space, e.g. "rain on a tin roof, distant thunder".

### Also on SandBase

Related: [`sonilo/1.1/text-to-music`](text-to-music.md), [`sonilo/1.1/video-to-music`](video-to-music.md), [`sonilo/1.1/video-to-sound-effects`](video-to-sound-effects.md).

---
Machine-readable: [`catalog/models/sonilo/1.1/text-to-sound-effects.json`](../../../../catalog/models/sonilo/1.1/text-to-sound-effects.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/text-to-sound-effects
