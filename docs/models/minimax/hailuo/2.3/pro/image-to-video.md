# MiniMax Hailuo 2.3 Pro Image to Video API: pricing, parameters and code examples

`minimax/hailuo/2.3/pro/image-to-video` · video generation model · MiniMax · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/minimax-2.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=minimax%2Fhailuo%2F2.3%2Fpro%2Fimage-to-video#inspect)

**Price:** $0.49 per call · **Modes:** async

MiniMax Hailuo 2.3 Pro by MiniMax animates a still image into a 6-second 1080P video with realistic motion and expressive characters.

## Pricing

- **$0.49 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fhailuo%2F2.3%2Fpro%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=minimax%2Fhailuo%2F2.3%2Fpro%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "minimax/hailuo/2.3/pro/image-to-video", "image": "https://static.sandbase.ai/examples/de44ef69-c470-4b15-9301-767263198fdf/input/11bdc5d4-7794-4c9d-92b2-006b6b46071d.jpg", "prompt": "The camera follows the mountain biker as they navigate a technical forest trail at high speed, wheels bouncing over roots and rocks. The rider approaches a jump, launching into the air with the bike, both rider and machine perfectly synchronized. They land smoothly and continue through tight turns, splashing through a stream crossing. Mud and water spray as the bike powers through challenging terrain. The atmosphere is wild and adventurous. Audio: Tires gripping dirt, gears shifting, heavy breathing, branches whipping past, and water splashing."}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('minimax/hailuo/2.3/pro/image-to-video', {'image': 'https://static.sandbase.ai/examples/de44ef69-c470-4b15-9301-767263198fdf/input/11bdc5d4-7794-4c9d-92b2-006b6b46071d.jpg', 'prompt': 'The camera follows the mountain biker as they navigate a technical forest trail at high speed, wheels bouncing over roots and rocks. The rider approaches a jump, launching into the air with the bike, both rider and machine perfectly synchronized. They land smoothly and continue through tight turns, splashing through a stream crossing. Mud and water spray as the bike powers through challenging terrain. The atmosphere is wild and adventurous. Audio: Tires gripping dirt, gears shifting, heavy breathing, branches whipping past, and water splashing.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("minimax/hailuo/2.3/pro/image-to-video", {
  "image": "https://static.sandbase.ai/examples/de44ef69-c470-4b15-9301-767263198fdf/input/11bdc5d4-7794-4c9d-92b2-006b6b46071d.jpg",
  "prompt": "The camera follows the mountain biker as they navigate a technical forest trail at high speed, wheels bouncing over roots and rocks. The rider approaches a jump, launching into the air with the bike, both rider and machine perfectly synchronized. They land smoothly and continue through tight turns, splashing through a stream crossing. Mud and water spray as the bike powers through challenging terrain. The atmosphere is wild and adventurous. Audio: Tires gripping dirt, gears shifting, heavy breathing, branches whipping past, and water splashing."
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
	result, err := c.Run(ctx, "minimax/hailuo/2.3/pro/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/de44ef69-c470-4b15-9301-767263198fdf/input/11bdc5d4-7794-4c9d-92b2-006b6b46071d.jpg",
		"prompt": "The camera follows the mountain biker as they navigate a technical forest trail at high speed, wheels bouncing over roots and rocks. The rider approaches a jump, launching into the air with the bike, both rider and machine perfectly synchronized. They land smoothly and continue through tight turns, splashing through a stream crossing. Mud and water spray as the bike powers through challenging terrain. The atmosphere is wild and adventurous. Audio: Tires gripping dirt, gears shifting, heavy breathing, branches whipping past, and water splashing.",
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
| `prompt_optimizer` | boolean |  | Whether to use the model's prompt optimizer default `true` |

## Details

Hailuo 2.3 Pro animates a still image into a 6-second 1080P video with expressive characters.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 2,000 characters. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `prompt_optimizer` | boolean | true | Let MiniMax rewrite the prompt for better results. |

### Billing

$0.49 per 6-second video.

| Request | Price |
|---|---|
| One video | $0.49 |

Failed runs are not charged.

### Prompting

- Describe the motion and camera in one or two sentences.

### Limits

- No audio track.

### Also on SandBase

Other Hailuo 2.3 endpoints: [`minimax/hailuo/2.3/pro/text-to-video`](text-to-video.md), [`minimax/hailuo/2.3/standard/text-to-video`](../standard/text-to-video.md), [`minimax/hailuo/2.3/standard/image-to-video`](../standard/image-to-video.md), [`minimax/hailuo/2.3-fast/pro/image-to-video`](../../2.3-fast/pro/image-to-video.md), [`minimax/hailuo/2.3-fast/standard/image-to-video`](../../2.3-fast/standard/image-to-video.md), [`minimax/h3/text-to-video`](../../../h3/text-to-video.md) (newer, with audio).

---
Machine-readable: [`catalog/models/minimax/hailuo/2.3/pro/image-to-video.json`](../../../../../../catalog/models/minimax/hailuo/2.3/pro/image-to-video.json) · Store page: https://www.sandbase.ai/model/minimax/hailuo/2.3/pro/image-to-video
