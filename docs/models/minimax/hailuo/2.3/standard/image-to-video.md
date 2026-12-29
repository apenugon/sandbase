# MiniMax Hailuo 2.3 Standard Image to Video API: pricing, parameters and code examples

`minimax/hailuo/2.3/standard/image-to-video` · video generation model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/minimax-2.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3%2Fstandard%2Fimage-to-video#inspect)

**Price:** $0.28–$0.56 per run in these examples (actual price may fall outside this range) · **Modes:** async

MiniMax Hailuo 2.3 Standard by MiniMax animates a still image into a 6 or 10 second 768P video with realistic motion.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=6 | 0.28 |
| duration=10 | 0.56 |

Formula: `(params.duration ?? 6) == 10 ? 0.56 : 0.28`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fhailuo%2F2.3%2Fstandard%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fhailuo%2F2.3%2Fstandard%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/hailuo/2.3/standard/image-to-video", "image": "https://static.sandbase.ai/examples/e9aed9c8-7fe4-4ee2-8220-cf4a6a900059/input/0fc605d5-9fe7-4069-a474-95d002581dfc.jpg", "prompt": "The space station slowly rotates in orbit, its solar panels tracking the sun. Earth rotates majestically in the background with weather patterns and landmasses drifting by. The station'\''s communication arrays adjust position. A small spacecraft approaches one of the docking ports. The scene captures the silent majesty of space and human engineering."}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/hailuo/2.3/standard/image-to-video', {'image': 'https://static.sandbase.ai/examples/e9aed9c8-7fe4-4ee2-8220-cf4a6a900059/input/0fc605d5-9fe7-4069-a474-95d002581dfc.jpg', 'prompt': "The space station slowly rotates in orbit, its solar panels tracking the sun. Earth rotates majestically in the background with weather patterns and landmasses drifting by. The station's communication arrays adjust position. A small spacecraft approaches one of the docking ports. The scene captures the silent majesty of space and human engineering."})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/hailuo/2.3/standard/image-to-video", {
  "image": "https://static.sandbase.ai/examples/e9aed9c8-7fe4-4ee2-8220-cf4a6a900059/input/0fc605d5-9fe7-4069-a474-95d002581dfc.jpg",
  "prompt": "The space station slowly rotates in orbit, its solar panels tracking the sun. Earth rotates majestically in the background with weather patterns and landmasses drifting by. The station's communication arrays adjust position. A small spacecraft approaches one of the docking ports. The scene captures the silent majesty of space and human engineering."
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "minimax/hailuo/2.3/standard/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/e9aed9c8-7fe4-4ee2-8220-cf4a6a900059/input/0fc605d5-9fe7-4069-a474-95d002581dfc.jpg",
		"prompt": "The space station slowly rotates in orbit, its solar panels tracking the sun. Earth rotates majestically in the background with weather patterns and landmasses drifting by. The station's communication arrays adjust position. A small spacecraft approaches one of the docking ports. The scene captures the silent majesty of space and human engineering.",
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
| `image` | string | yes | URL of the image to use as the first frame  |
| `prompt` | string | yes | Text prompt for video generation  |
| `duration` | integer |  | The duration of the video in seconds. one of: `6`, `10`; default `6` |
| `prompt_optimizer` | boolean |  | Whether to use the model's prompt optimizer default `true` |

## Details

Hailuo 2.3 Standard: animate an image into a 6 or 10 second 768P video.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,000 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `duration` | 6 / 10 | 6 | Output length in seconds. |
| `prompt_optimizer` | boolean | true | Let MiniMax rewrite the prompt for better results. |

### Billing

$0.28 for 6 seconds, $0.56 for 10 seconds.

| Output | Price |
|---|---|
| 6s (default) | $0.28 |
| 10s | $0.56 |

Failed runs are not charged.

### Prompting

- Describe the motion and camera in one or two sentences.

### Limits

- No audio track.

### Also on SandBase

Other Hailuo 2.3 endpoints: [`minimax/hailuo/2.3/pro/text-to-video`](../pro/text-to-video.md), [`minimax/hailuo/2.3/pro/image-to-video`](../pro/image-to-video.md), [`minimax/hailuo/2.3/standard/text-to-video`](text-to-video.md), [`minimax/hailuo/2.3-fast/pro/image-to-video`](../../2.3-fast/pro/image-to-video.md), [`minimax/hailuo/2.3-fast/standard/image-to-video`](../../2.3-fast/standard/image-to-video.md), [`minimax/h3/text-to-video`](../../../h3/text-to-video.md) (newer, with audio).

---
Machine-readable: [`catalog/models/minimax/hailuo/2.3/standard/image-to-video.json`](../../../../../../catalog/models/minimax/hailuo/2.3/standard/image-to-video.json) · Store page: https://www.sandbase.ai/model/minimax/hailuo/2.3/standard/image-to-video
