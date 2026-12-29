# Stable Audio 2.5 Inpaint API: pricing, parameters and code examples

`stability-ai/stable-audio/2.5/inpaint` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/stability-ai-2.md) · [Browse by type](../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F2.5%2Finpaint#inspect)

**Price:** $0.2 per call · **Modes:** async

Stable Audio 2.5 Inpaint by Stability AI regenerates a chosen time range of an existing clip from a text prompt and keeps the rest, producing up to 190 seconds of audio.

## Pricing

- **$0.2 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F2.5%2Finpaint#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F2.5%2Finpaint#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/2.5/inpaint", "audio": "https://static.sandbase.ai/examples/c238d72a-140f-4815-a2f0-a9bcf0a6fa0f/input/ceb2f3f1-cfa6-4783-bf48-cff4566366a0.mp3", "duration": 45, "mask_end": 40, "mask_start": 15, "prompt": "Lofi hip hop beat, chillhop"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/2.5/inpaint', {'audio': 'https://static.sandbase.ai/examples/c238d72a-140f-4815-a2f0-a9bcf0a6fa0f/input/ceb2f3f1-cfa6-4783-bf48-cff4566366a0.mp3', 'duration': 45, 'mask_end': 40, 'mask_start': 15, 'prompt': 'Lofi hip hop beat, chillhop'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stability-ai/stable-audio/2.5/inpaint", {
  "audio": "https://static.sandbase.ai/examples/c238d72a-140f-4815-a2f0-a9bcf0a6fa0f/input/ceb2f3f1-cfa6-4783-bf48-cff4566366a0.mp3",
  "duration": 45,
  "mask_end": 40,
  "mask_start": 15,
  "prompt": "Lofi hip hop beat, chillhop"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "stability-ai/stable-audio/2.5/inpaint", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/c238d72a-140f-4815-a2f0-a9bcf0a6fa0f/input/ceb2f3f1-cfa6-4783-bf48-cff4566366a0.mp3",
		"duration": 45,
		"mask_end": 40,
		"mask_start": 15,
		"prompt": "Lofi hip hop beat, chillhop",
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
| `seed` | integer |  | Random seed for reproducible outputs.  |
| `audio` | string | yes | Source audio file or URL. Only the masked region is regenerated.  |
| `prompt` | string | yes | Text description of what the masked region should become.  |
| `duration` | integer |  | Length of the generated audio in seconds (1–190). default `190`; range 1–190 |
| `mask_end` | integer |  | End of the region to regenerate, in seconds (0–190). Must be greater than mask_start. default `190`; range 0–190 |
| `mask_start` | integer |  | Start of the region to regenerate, in seconds (0–190). default `30`; range 0–190 |

## Details

Regenerates one time range of a source clip from a prompt and keeps the rest, up to 190 seconds of output.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of what the masked region should become. |
| `audio` | audio file or URL, required | — | Source audio file or URL. Only the masked region is regenerated. |
| `mask_start` | integer 0–190 | 30 | Start of the region to regenerate, in seconds. |
| `mask_end` | integer 0–190 | 190 | End of the region to regenerate; must be after `mask_start`. |
| `duration` | integer 1–190 | 190 | Length of the generated audio in seconds (1–190). |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.20 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.20 |
| 10 tracks | $2.00 |

Failed runs are not charged.

### Prompting

- Describe only what the masked region should contain; keep `duration` equal to the source length to avoid padding.

### Also on SandBase

Related: [`stability-ai/stable-audio/2.5/audio-to-audio`](audio-to-audio.md), [`stability-ai/stable-audio/2.5/text-to-audio`](text-to-audio.md), [`stability-ai/stable-audio/3/medium/audio-inpainting`](../3/medium/audio-inpainting.md).

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/2.5/inpaint.json`](../../../../../catalog/models/stability-ai/stable-audio/2.5/inpaint.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/2.5/inpaint
