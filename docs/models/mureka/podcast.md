# Mureka Podcast API: pricing, parameters and code examples

`mureka/podcast` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mureka.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fpodcast#inspect)

**Price:** variable (reference: $0.115) · **Modes:** async

Mureka Podcast generates multi-speaker podcast audio from up to 10 ordered conversation turns, each with its own text and built-in voice.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 60.0) / 60.0 * 0.115`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fpodcast#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fpodcast#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/podcast", "conversations": [{"text": "Welcome back to the show. Today we talk about AI music.", "voice": "Ethan"}, {"text": "Thanks, it is a great time to be making songs.", "voice": "Victoria"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/podcast', {'conversations': [{'text': 'Welcome back to the show. Today we talk about AI music.', 'voice': 'Ethan'}, {'text': 'Thanks, it is a great time to be making songs.', 'voice': 'Victoria'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/podcast", {
  "conversations": [
    {
      "text": "Welcome back to the show. Today we talk about AI music.",
      "voice": "Ethan"
    },
    {
      "text": "Thanks, it is a great time to be making songs.",
      "voice": "Victoria"
    }
  ]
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
	result, err := c.Run(ctx, "mureka/podcast", sandbase.Params{
		"conversations": []any{map[string]any{
			"text": "Welcome back to the show. Today we talk about AI music.",
			"voice": "Ethan",
		}, map[string]any{
			"text": "Thanks, it is a great time to be making songs.",
			"voice": "Victoria",
		}},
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
| `conversations` | array | yes | Ordered conversation turns (1–10). Each turn has `text` (1–400 characters) and `voice` (`Ethan`, `Victoria`, `Jake`, `Luna` or `Emma`).  |

## Details

Mureka Podcast turns an ordered script of up to 10 turns (400 characters each) into one multi-speaker audio file, with a built-in voice per turn.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `conversations` | array of `{text, voice}`, required, 1–10 turns | — | `text` up to 400 chars; `voice` is `Ethan` / `Victoria` / `Jake` / `Luna` / `Emma`. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.115 per minute of generated audio, prorated by the second. The quote before submission assumes 1 minute; the final charge uses the measured output length.

| Audio length | Price |
|---|---|
| 1 min | $0.115 |
| 5 min | $0.575 |
| 10 min | $1.15 |

Failed runs are not charged.

### Prompting

- Alternate voices between turns to make the speakers easy to tell apart.

### Also on SandBase

Related: [`mureka/speech`](speech.md).

---
Machine-readable: [`catalog/models/mureka/podcast.json`](../../../catalog/models/mureka/podcast.json) · Store page: https://www.sandbase.ai/model/mureka/podcast
