# PixVerse Sound Effects API: pricing, parameters and code examples

`pixverse/sound-effects` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pixverse.md) · [Browse by type](../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fsound-effects#inspect)

**Price:** variable (reference: $0.6) · **Modes:** async

PixVerse Sound Effects generates a soundtrack of effects and ambience for a silent or existing video, optionally guided by a text prompt and mixed with the original audio.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `Math.ceil((usage.duration ?? media_duration(params.video) ?? 30.0) / 5.0) * 0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fsound-effects#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fsound-effects#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/sound-effects", "prompt": "crunching snow footsteps, cold wind, distant birds", "video": "https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/sound-effects', {'prompt': 'crunching snow footsteps, cold wind, distant birds', 'video': 'https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/sound-effects", {
  "prompt": "crunching snow footsteps, cold wind, distant birds",
  "video": "https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4"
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
	result, err := c.Run(ctx, "pixverse/sound-effects", sandbase.Params{
		"prompt": "crunching snow footsteps, cold wind, distant birds",
		"video": "https://static.sandbase.ai/examples/267a0794-2d9b-44fe-afe4-f820e49b3e03/input/e31723d2-700a-4a72-a9bb-3d57f46ec56d.mp4",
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
| `video` | string | yes | URL of the input video to add sound effects to  |
| `prompt` | string |  | Description of the sound effect to generate. If empty, a random sound effect will be generated default `""` |
| `original_sound_switch` | boolean |  | Whether to keep the original audio from the video default `false` |

## Details

PixVerse Sound Effects generates a soundtrack of effects and ambience for a silent or existing video, optionally guided by a text prompt and mixed with the original audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Text instruction. |
| `video` | video URL, required | — | Input video URL. |
| `original_sound_switch` | boolean | false | Keep the input video's original audio. |
### Billing
You pay $0.10 per started 5 seconds of input video:
| Video length | Price |
|---|---|
| 5s | $0.10 |
| 10s | $0.20 |
| 30s | $0.60 |
Failed runs are not charged.
### Prompting
- Name the sounds you want ("rain on a tin roof, distant thunder"); leave `prompt` empty to let the model choose.
### Also on SandBase
Related: [`pixverse/v6/image-to-video`](v6/image-to-video.md), [`pixverse/v6/text-to-video`](v6/text-to-video.md).

---
Machine-readable: [`catalog/models/pixverse/sound-effects.json`](../../../catalog/models/pixverse/sound-effects.json) · Store page: https://www.sandbase.ai/model/pixverse/sound-effects
