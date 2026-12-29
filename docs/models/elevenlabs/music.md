# ElevenLabs Music API: pricing, parameters and code examples

`elevenlabs/music` · audio model · ElevenLabs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/elevenlabs.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=elevenlabs%2Fmusic#inspect)

**Price:** $0.6–$6 per run in these examples (actual price may fall outside this range) · **Modes:** async

Music is ElevenLabs's AI audio generation model. Produce high-quality music tracks, sound effects, and audio landscapes from natural language prompts.

## Pricing

- Depends on parameters (`params.music_length_ms`).

| parameters | USD |
|---|---|
| music_length_ms=3000 | 0.6 |
| music_length_ms=600000 | 6 |

Formula: `Math.max(1.0, Math.ceil((params.music_length_ms ?? 60000) / 60000.0)) * 0.6`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fmusic#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=elevenlabs%2Fmusic#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "elevenlabs/music", "prompt": "Mysterious original soundtrack, themes of jungle, rainforest, nature, woodwinds, busy rhythmic tribal percussion."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('elevenlabs/music', {'prompt': 'Mysterious original soundtrack, themes of jungle, rainforest, nature, woodwinds, busy rhythmic tribal percussion.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("elevenlabs/music", {
  "prompt": "Mysterious original soundtrack, themes of jungle, rainforest, nature, woodwinds, busy rhythmic tribal percussion."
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
	result, err := c.Run(ctx, "elevenlabs/music", sandbase.Params{
		"prompt": "Mysterious original soundtrack, themes of jungle, rainforest, nature, woodwinds, busy rhythmic tribal percussion.",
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
| `prompt` | string | yes | The text prompt describing the music to generate  |
| `music_length_ms` | integer |  | The length of the song to generate in milliseconds (3000-600000). If not provided, the model will choose a length based on the prompt. range 3000–600000 |
| `force_instrumental` | boolean |  | If true, guarantees that the generated song will be instrumental. default `false` |

## Details

ElevenLabs Music generates songs or instrumentals from a prompt, 3 seconds to 10 minutes long.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Genre, mood, instruments, vocals, and lyrics. |
| `force_instrumental` | boolean | false | Generate without vocals. |
| `music_length_ms` | integer 3000–600000 | — | Length in milliseconds (3,000–600,000). |

### Billing

$0.60 per started minute, with a one-minute minimum. Without `music_length_ms` the quote assumes 1 minute.

| Length | Price |
|---|---|
| 30s | $0.60 |
| 60s | $0.60 |
| 150s | $1.80 |
| 600s | $6.00 |

Failed runs are not charged.

### Prompting

- Describe structure and vocals; put lyrics in the prompt if you need exact words.

### Limits

- Up to 10 minutes.

### Also on SandBase

Other ElevenLabs Music versions: [`elevenlabs/music/2`](music/2.md), [`elevenlabs/music/2.5`](music/2.5.md).

---
Machine-readable: [`catalog/models/elevenlabs/music.json`](../../../catalog/models/elevenlabs/music.json) · Store page: https://www.sandbase.ai/model/elevenlabs/music
