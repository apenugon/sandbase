# Stable Audio 3 Small SFX Base Audio Inpainting API: pricing, parameters and code examples

`stability-ai/stable-audio/3/small/sfx/base/audio-inpainting` · audio model · Stability AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../../docs/platforms/stability-ai-2.md) · [Browse by type](../../../../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-inpainting#inspect)

**Price:** $0.0331 per call · **Modes:** async

Stable Audio 3 Small SFX Base by Stability AI regenerates a chosen time range inside an existing clip from a text prompt and leaves the rest untouched. It runs the non-distilled base checkpoint (50 sampling steps), which is slower and costs more than the post-trained version.

## Pricing

- **$0.0331 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-inpainting#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stability-ai%2Fstable-audio%2F3%2Fsmall%2Fsfx%2Fbase%2Faudio-inpainting#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stability-ai/stable-audio/3/small/sfx/base/audio-inpainting", "audio": "https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav", "mask_end_seconds": 8, "mask_start_seconds": 4, "prompt": "Glass shattering and debris falling"}'
```

**Python** ([sdk/python](../../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stability-ai/stable-audio/3/small/sfx/base/audio-inpainting', {'audio': 'https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav', 'mask_end_seconds': 8, 'mask_start_seconds': 4, 'prompt': 'Glass shattering and debris falling'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stability-ai/stable-audio/3/small/sfx/base/audio-inpainting", {
  "audio": "https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav",
  "mask_end_seconds": 8,
  "mask_start_seconds": 4,
  "prompt": "Glass shattering and debris falling"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "stability-ai/stable-audio/3/small/sfx/base/audio-inpainting", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/e5b1aa10-bad7-419b-817d-0901e5f7f6da/input/3aa79cbd-7a30-4451-a4ac-63a1eb26598e.wav",
		"mask_end_seconds": 8,
		"mask_start_seconds": 4,
		"prompt": "Glass shattering and debris falling",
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
| `output_format` | string |  | Audio container format. one of: `mp3`, `wav`, `flac`, `ogg`, `opus`, `m4a`, `aac`; default `"mp3"` |
| `negative_prompt` | string |  | Qualities to avoid in the output. default `""` |
| `mask_end_seconds` | number | yes | End of the region to regenerate, in seconds (0–120). Must be greater than mask_start_seconds. range 0–120 |
| `mask_start_seconds` | number | yes | Start of the region to regenerate, in seconds (0–120). range 0–120 |

## Details

Regenerates one time range of a source clip from a prompt (mask up to 120 s) and keeps the rest. It uses the non-distilled base checkpoint (50 sampling steps).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text description of what the masked region should become. |
| `audio` | audio file or URL, required | — | Source audio file or URL. Only the masked region is regenerated. |
| `mask_start_seconds` | number 0–120, required | — | Start of the region to regenerate, in seconds. |
| `mask_end_seconds` | number 0–120, required | — | End of the region to regenerate; must be after `mask_start_seconds`. |
| `output_format` | `mp3` / `wav` / `flac` / `ogg` / `opus` / `m4a` / `aac` | `mp3` | Output file format. |
| `negative_prompt` | string | — | What to avoid. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

$0.0331 per generation, regardless of duration or settings.

| Request | Price |
|---|---|
| One track | $0.0331 |
| 10 tracks | $0.331 |

Failed runs are not charged.

### Prompting

- Describe only what the masked region should contain; keep the mask short so the edges blend with the source.

### Also on SandBase

Related: [`stability-ai/stable-audio/3/small/sfx/base/text-to-audio`](text-to-audio.md), [`stability-ai/stable-audio/3/small/sfx/base/audio-to-audio`](audio-to-audio.md), [`stability-ai/stable-audio/3/small/sfx/base/audio-outpainting`](audio-outpainting.md), [`stability-ai/stable-audio/3/small/sfx/audio-inpainting`](../audio-inpainting.md).

---
Machine-readable: [`catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting.json`](../../../../../../../../catalog/models/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting.json) · Store page: https://www.sandbase.ai/model/stability-ai/stable-audio/3/small/sfx/base/audio-inpainting
