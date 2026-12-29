# LTX 2.3 Pro Retake API: pricing, parameters and code examples

`lightricks/ltx-2.3-pro/retake` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lightricks.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lightricks%2Fltx-2.3-pro%2Fretake#inspect)

**Price:** $0.2–$2 per run in these examples (actual price may fall outside this range) · **Modes:** async

LTX 2.3 Pro Retake by Lightricks regenerates a 2 to 20 second section of an existing clip from a text prompt while keeping the rest of the video unchanged.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=2 | 0.2 |
| duration=5 | 0.5 |
| duration=20 | 2 |

Formula: `(params.duration ?? 5) * 0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.3-pro%2Fretake#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.3-pro%2Fretake#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.3-pro/retake", "prompt": "Change flower to red rose", "video": "https://static.sandbase.ai/examples/ab43871c-ff3d-4c88-b2cf-b426f17f6b80/input/cce568b6-3e5b-4354-838c-5b2331f78ee9.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.3-pro/retake', {'prompt': 'Change flower to red rose', 'video': 'https://static.sandbase.ai/examples/ab43871c-ff3d-4c88-b2cf-b426f17f6b80/input/cce568b6-3e5b-4354-838c-5b2331f78ee9.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lightricks/ltx-2.3-pro/retake", {
  "prompt": "Change flower to red rose",
  "video": "https://static.sandbase.ai/examples/ab43871c-ff3d-4c88-b2cf-b426f17f6b80/input/cce568b6-3e5b-4354-838c-5b2331f78ee9.mp4"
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
	result, err := c.Run(ctx, "lightricks/ltx-2.3-pro/retake", sandbase.Params{
		"prompt": "Change flower to red rose",
		"video": "https://static.sandbase.ai/examples/ab43871c-ff3d-4c88-b2cf-b426f17f6b80/input/cce568b6-3e5b-4354-838c-5b2331f78ee9.mp4",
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
| `video` | string | yes | The URL of the video to retake  |
| `prompt` | string | yes | The prompt to retake the video with  |
| `duration` | integer |  | The duration of the video to retake in seconds default `5`; range 2–20 |

## Details

LTX 2.3 Pro retake: regenerate part of an existing clip from a prompt while keeping the rest.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 5,000 characters. |
| `video` | video URL, required | — | Source clip. |
| `duration` | integer 2–20 | 5 | Length of the section to regenerate. |

### Billing

$0.10 per regenerated second.

| Output | Price |
|---|---|
| 2s | $0.20 |
| 5s (default) | $0.50 |
| 10s | $1.00 |

Failed runs are not charged.

### Prompting

- Describe what should happen in the retaken section.

### Also on SandBase

Other LTX 2.3 endpoints: [`lightricks/ltx-2.3-pro/text-to-video`](text-to-video.md), [`lightricks/ltx-2.3-pro/image-to-video`](image-to-video.md), [`lightricks/ltx-2.3-pro/audio-to-video`](audio-to-video.md), [`lightricks/ltx-2.3-pro/video-extend`](video-extend.md).

---
Machine-readable: [`catalog/models/lightricks/ltx-2.3-pro/retake.json`](../../../../catalog/models/lightricks/ltx-2.3-pro/retake.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.3-pro/retake
