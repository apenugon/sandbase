# ACE-Step Prompt to Audio API: pricing, parameters and code examples

`ace/ace-step/prompt-to-audio` · audio model · ACE Studio · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/ace-studio.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ace%2Face-step%2Fprompt-to-audio#inspect)

**Price:** $0.001–$0.048 per run in these examples (actual price may fall outside this range) · **Modes:** async

ACE-Step Prompt to Audio turns a plain-language music brief into a complete song up to 4 minutes, writing the genre tags and lyrics for you, or an instrumental track.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=5 | 0.001 |
| duration=60 | 0.012 |
| duration=240 | 0.048 |

Formula: `(params.duration ?? 60.0) * 0.0002`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ace%2Face-step%2Fprompt-to-audio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ace%2Face-step%2Fprompt-to-audio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step/prompt-to-audio", "prompt": "A lofi hiphop song with a chill vibe about a sunny day on the boardwalk."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ace/ace-step/prompt-to-audio', {'prompt': 'A lofi hiphop song with a chill vibe about a sunny day on the boardwalk.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ace/ace-step/prompt-to-audio", {
  "prompt": "A lofi hiphop song with a chill vibe about a sunny day on the boardwalk."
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
	result, err := c.Run(ctx, "ace/ace-step/prompt-to-audio", sandbase.Params{
		"prompt": "A lofi hiphop song with a chill vibe about a sunny day on the boardwalk.",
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
| `seed` | integer |  | Random seed for reproducible results. Leave empty for a random seed.  |
| `prompt` | string | yes | Description of the song to generate. ACE-Step writes the tags and lyrics from it.  |
| `duration` | number |  | Length of the generated audio in seconds (5–240). default `60`; range 5–240 |
| `instrumental` | boolean |  | When true, generates an instrumental track without vocals. default `false` |

## Details

ACE-Step Prompt to Audio writes a full song up to 4 minutes from a plain-language brief; it generates the tags and lyrics itself.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Genre, mood, and what the song is about. |
| `instrumental` | boolean | false | Generate without vocals. |
| `duration` | number 5–240 | 60 | Length in seconds. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Output

| Field | Notes |
|---|---|
| `url` | WAV file. |
| `tags` | Genre tags ACE-Step wrote. |
| `lyrics` | Lyrics ACE-Step wrote. |
| `seed` | Seed used; pass it back to reproduce. |

### Billing

$0.0002 per second of generated audio.

| Length | Price |
|---|---|
| 30 s | $0.006 |
| 60 s | $0.012 |
| 240 s | $0.048 |

Failed runs are not charged.

### Prompting

- Say what the song is about; the returned `tags` and `lyrics` can be edited and sent to `ace/ace-step`.

### Also on SandBase

Related: [`ace/ace-step`](../ace-step.md), [`ace/ace-step/audio-to-audio`](audio-to-audio.md), [`ace/ace-step/audio-inpaint`](audio-inpaint.md), [`ace/ace-step/audio-outpaint`](audio-outpaint.md).

---
Machine-readable: [`catalog/models/ace/ace-step/prompt-to-audio.json`](../../../../catalog/models/ace/ace-step/prompt-to-audio.json) · Store page: https://www.sandbase.ai/model/ace/ace-step/prompt-to-audio
