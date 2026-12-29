# Lyria 2 API: pricing, parameters and code examples

`google/lyria-2` · audio model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Flyria-2#inspect)

**Price:** $0.1 per run · **Modes:** async

Lyria 2 is Google's text-to-music model that generates a 30-second instrumental track as 48 kHz WAV audio from a description of genre, mood, instruments, and tempo.

## Pricing

- **$0.1 per run** (USD)
- Formula: `0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Flyria-2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Flyria-2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/lyria-2", "negative_prompt": "vocals, slow tempo", "prompt": "A lush, ambient soundscape featuring the serene sounds of a flowing river, complemented by the distant chirping of birds, and a gentle, melancholic piano melody that slowly unfolds."}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/lyria-2', {'negative_prompt': 'vocals, slow tempo', 'prompt': 'A lush, ambient soundscape featuring the serene sounds of a flowing river, complemented by the distant chirping of birds, and a gentle, melancholic piano melody that slowly unfolds.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/lyria-2", {
  "negative_prompt": "vocals, slow tempo",
  "prompt": "A lush, ambient soundscape featuring the serene sounds of a flowing river, complemented by the distant chirping of birds, and a gentle, melancholic piano melody that slowly unfolds."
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
	result, err := c.Run(ctx, "google/lyria-2", sandbase.Params{
		"negative_prompt": "vocals, slow tempo",
		"prompt": "A lush, ambient soundscape featuring the serene sounds of a flowing river, complemented by the distant chirping of birds, and a gentle, melancholic piano melody that slowly unfolds.",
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
| `prompt` | string | yes | Description of the music to generate: genre, mood, instruments, tempo. Up to 2000 characters.  |
| `negative_prompt` | string |  | What to exclude from the generated audio. default `"low quality"` |

## Details

Lyria 2 is Google's instrumental music model: one 30-second 48 kHz WAV clip per request.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, up to 2000 chars, required | — | Genre, mood, instruments, tempo. |
| `negative_prompt` | string | `low quality` | What to leave out, e.g. `vocals`. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.10 per 30-second clip.

| Request | Price |
|---|---|
| One clip | $0.10 |
| 10 clips | $1.00 |

Failed runs are not charged.

### Prompting

- Lyria 2 makes instrumentals only; describe instruments and mood rather than lyrics.

### Also on SandBase

Related: [`google/lyria-3.5`](lyria-3.5.md), [`google/lyria-3-clip-preview`](lyria-3-clip-preview.md), [`google/lyria-3-pro-preview`](lyria-3-pro-preview.md).

---
Machine-readable: [`catalog/models/google/lyria-2.json`](../../../catalog/models/google/lyria-2.json) · Store page: https://www.sandbase.ai/model/google/lyria-2
