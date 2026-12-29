# Stable Audio Open API: pricing, parameters and code examples

`stability-ai/stable-audio/open` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/stability-ai-2.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2Fopen#inspect)

**Price:** $0.02 per call · **Modes:** async

Stable Audio Open by Stability AI is an open-weight model that generates short music loops, drum beats and sound effects up to 47 seconds from a text prompt.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2Fopen#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2Fopen#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/open", "prompt": "128 BPM tech house drum loop"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/open', {'prompt': '128 BPM tech house drum loop'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stability-ai/stable-audio/open", {
  "prompt": "128 BPM tech house drum loop"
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
	result, err := c.Run(ctx, "stability-ai/stable-audio/open", sandbase.Params{
		"prompt": "128 BPM tech house drum loop",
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
| `prompt` | string | yes | Text description of the audio to generate.  |
| `duration` | integer |  | Length of the generated audio in seconds (1–47). default `30`; range 1–47 |
| `seconds_start` | integer |  | Start point of the clip to generate, in seconds (0–47). default `0`; range 0–47 |

## Details

Open-weight model for short music loops, drum beats, and sound effects up to 47 seconds from a text prompt.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of the audio to generate. |
| `duration` | integer 1–47 | 30 | Length of the generated audio in seconds (1–47). |
| `seconds_start` | integer 0–47 | 0 | Start point of the clip to generate, in seconds. |

### Billing

$0.02 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.02 |
| 10 tracks | $0.20 |

Failed runs are not charged.

### Prompting

- Include tempo and genre (e.g. "128 BPM tech house drum loop"); the model works best on loops and one-shots.

### Also on SandBase

Related: [`stability-ai/stable-audio/2.5/text-to-audio`](2.5/text-to-audio.md), [`stability-ai/stable-audio/3/small/sfx/text-to-audio`](3/small/sfx/text-to-audio.md).

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/open.json`](../../../../catalog/models/stability-ai/stable-audio/open.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/open
