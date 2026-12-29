# MiniMax H3 Max Text to Video API: pricing, parameters and code examples

`minimax/h3-max/text-to-video` · video generation model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/minimax-2.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fh3-max%2Ftext-to-video#inspect)

**Price:** $0.25–$1.2 per run in these examples (actual price may fall outside this range) · **Modes:** async

MiniMax H3 Max by MiniMax turns a text prompt into a 5-15 second video with native audio at 480P or 768P, generating faster than MiniMax H3.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="480P" | 0.25 |
| duration=5, resolution="768P" | 0.4 |
| duration=15, resolution="480P" | 0.75 |
| duration=15, resolution="768P" | 1.2 |

Formula: `(params.duration ?? 5) * ((params.resolution ?? "768P") == "480P" ? 0.05 : 0.08)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fh3-max%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fh3-max%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/h3-max/text-to-video", "prompt": "A white kitten chases a butterfly across a sunlit garden. Gentle camera tracking, natural movement, soft afternoon light filtering through the leaves."}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/h3-max/text-to-video', {'prompt': 'A white kitten chases a butterfly across a sunlit garden. Gentle camera tracking, natural movement, soft afternoon light filtering through the leaves.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/h3-max/text-to-video", {
  "prompt": "A white kitten chases a butterfly across a sunlit garden. Gentle camera tracking, natural movement, soft afternoon light filtering through the leaves."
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
	result, err := c.Run(ctx, "minimax/h3-max/text-to-video", sandbase.Params{
		"prompt": "A white kitten chases a butterfly across a sunlit garden. Gentle camera tracking, natural movement, soft afternoon light filtering through the leaves.",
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
| `prompt` | string | yes | Text prompt for video generation  |
| `duration` | integer |  | The duration of the video in seconds. default `5`; range 5–15 |
| `resolution` | string |  | The native generation resolution of the video. one of: `480P`, `768P`; default `"768P"` |
| `aspect_ratio` | string |  | Aspect ratio of the generated video. one of: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`; default `"16:9"` |
| `prompt_expansion_mode` | string |  | How much effort to spend rewriting the prompt before generation. `balanced` returns in about a second; `quality` spends up to ~30 seconds on a richer prompt. one of: `balanced`, `quality`; default `"balanced"` |

## Details

MiniMax H3 Max turns a prompt into a 5–15 second video with native audio at 480P or 768P, faster than H3.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 50,000 characters. |
| `aspect_ratio` | `21:9` / `16:9` / `4:3` / `1:1` / `3:4` / `9:16` | `16:9` | Output frame shape. |
| `resolution` | `480P` / `768P` | `768P` | Sets the per-second rate. |
| `duration` | integer 5–15 | 5 | Output length in seconds. |
| `prompt_expansion_mode` | `balanced` / `quality` | `balanced` | `balanced` rewrites the prompt lightly; `quality` expands it more for richer detail. |

### Billing

You pay for output seconds: $0.08 at 768P and $0.05 at 480P.

| Output | 768P | 480P |
|---|---|---|
| 5s (default) | $0.40 | $0.25 |
| 10s | $0.80 | $0.50 |
| 15s | $1.20 | $0.75 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound in order.
- Quote dialogue and name the speaker.

### Limits

- Clips are 5–15 seconds.

### Also on SandBase

Other MiniMax H3 Max endpoints: [`minimax/h3-max/image-to-video`](image-to-video.md), [`minimax/h3-max/reference-to-video`](reference-to-video.md), [`minimax/h3/text-to-video`](../h3/text-to-video.md) (2K).

---
Machine-readable: [`catalog/models/minimax/h3-max/text-to-video.json`](../../../../catalog/models/minimax/h3-max/text-to-video.json) · Store page: https://www.sandbase.ai/model/minimax/h3-max/text-to-video
