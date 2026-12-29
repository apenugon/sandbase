# CassetteAI Music Generator API: pricing, parameters and code examples

`cassetteai/music-generator` · audio model · CassetteAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/cassetteai.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=cassetteai%2Fmusic-generator#inspect)

**Price:** $0.003333–$0.06 per run in these examples (actual price may fall outside this range) · **Modes:** async

CassetteAI Music Generator creates instrumental music from a text prompt as 44.1 kHz stereo audio, from 10 seconds to 3 minutes long. A 30-second sample is ready in about 2 seconds.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=10 | 0.003333 |
| duration=30 | 0.01 |
| duration=180 | 0.06 |

Formula: `(params.duration ?? 30.0) / 60.0 * 0.02`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=cassetteai%2Fmusic-generator#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=cassetteai%2Fmusic-generator#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cassetteai/music-generator", "duration": 30, "prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cassetteai/music-generator', {'duration': 30, 'prompt': 'Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("cassetteai/music-generator", {
  "duration": 30,
  "prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM."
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
	result, err := c.Run(ctx, "cassetteai/music-generator", sandbase.Params{
		"duration": 30,
		"prompt": "Smooth chill hip-hop beat with mellow piano melodies, deep bass, and soft drums, perfect for a night drive. Key: D Minor, Tempo: 90 BPM.",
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
| `prompt` | string | yes | The prompt to generate music from. Genre, instruments, key and tempo work well.  |
| `duration` | integer |  | Length of the generated music in seconds (10–180). default `30`; range 10–180 |

## Details

CassetteAI Music Generator creates 44.1 kHz stereo music from a prompt, 10 seconds to 3 minutes long, in seconds.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Music description. |
| `duration` | integer 10–180 | 30 | Length in seconds; sets the price. |

### Billing

$0.02 per minute of generated music, prorated by `duration`.

| Length | Price |
|---|---|
| 30 s (default) | $0.01 |
| 1 min | $0.02 |
| 3 min | $0.06 |

Failed runs are not charged.

### Prompting

- Name genre, instruments, mood, key and tempo (BPM).

### Also on SandBase

Related: [`cassetteai/sound-effects-generator`](sound-effects-generator.md).

---
Machine-readable: [`catalog/models/cassetteai/music-generator.json`](../../../catalog/models/cassetteai/music-generator.json) · Store page: https://www.sandbase.ai/model/cassetteai/music-generator
