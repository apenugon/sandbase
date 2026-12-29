# Lyria 4 API: pricing, parameters and code examples

`google/lyria-4` · audio model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Flyria-4#inspect)

**Price:** $0.1 per run · **Modes:** async

Lyria 4 is Google DeepMind's music generation model, released on December 15, 2026. It writes full songs from 45 seconds to 5 minutes, with verses, choruses, bridges, vocals and lyrics, as 48 kHz stereo audio from a text prompt.

## Pricing

- **$0.1 per run** (USD)
- Formula: `0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Flyria-4#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Flyria-4#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/lyria-4", "prompt": "A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/lyria-4', {'prompt': 'A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/lyria-4", {
  "prompt": "A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute."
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
	result, err := c.Run(ctx, "google/lyria-4", sandbase.Params{
		"prompt": "A warm neo-soul track with Rhodes piano, brushed drums and a smooth male vocal about late-night city lights, 85 BPM, about 1 minute.",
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
| `prompt` | string | yes | The text prompt describing the song: genre, mood, instrumentation, tempo, vocals, lyrics and structure. Use duration hints (e.g. 'a 3-minute track', 45 seconds to 5 minutes) or section markers like '[0:00-0:30] Intro:…  |

## Details

Lyria 4 is Google DeepMind's music model for full songs from 45 seconds to 5 minutes: verses, choruses, and bridges with vocals and lyrics, rendered as 48 kHz stereo audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Genre, mood, instruments, tempo, vocals, lyrics, and structure. Up to 5,000 characters. |

### Prompting

- Say the length you want (45 seconds to 5 minutes), or lay out sections with timestamps such as `[0:00-0:20] Intro: soft piano`.
- Put lyrics in the prompt to have them sung; otherwise the model writes its own.
- Name instruments, tempo (BPM), and vocal style for more control.

### Billing

$0.10 per song, whatever its length. Failed runs are not charged.

### Also on SandBase

Related: [`google/lyria-3.5`](lyria-3.5.md), [`google/lyria-3-pro-preview`](lyria-3-pro-preview.md).

---
Machine-readable: [`catalog/models/google/lyria-4.json`](../../../catalog/models/google/lyria-4.json) · Store page: https://www.sandbase.ai/model/google/lyria-4
