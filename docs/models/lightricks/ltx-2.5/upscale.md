# Ltx 2.5 Upscale API: pricing, parameters and code examples

`lightricks/ltx-2.5/upscale` · video generation model · Lightricks · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/lightricks.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lightricks%2Fltx-2.5%2Fupscale#inspect)

**Price:** variable (reference: $0.4) · **Modes:** async

Ltx 2.5 Upscale by Lightricks upscales an H.264 or HEVC video of up to 200 MB, with a short side of at least 480 pixels, to a target resolution of 1080p, 4K, or 8K.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * ((params.resolution ?? '1080p') == '1080p' ? 0.08 : (params.resolution ?? '1080p') == '4k' ? 0.30 : 1.20)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.5%2Fupscale#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lightricks%2Fltx-2.5%2Fupscale#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lightricks/ltx-2.5/upscale", "resolution": "4k", "video": "https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lightricks/ltx-2.5/upscale', {'resolution': '4k', 'video': 'https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lightricks/ltx-2.5/upscale", {
  "resolution": "4k",
  "video": "https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4"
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
	result, err := c.Run(ctx, "lightricks/ltx-2.5/upscale", sandbase.Params{
		"resolution": "4k",
		"video": "https://static.sandbase.ai/examples/f9027f0e-5616-4907-bea8-566f8bad5e11/input/d63677af-527b-4483-8a0c-eac01c3b563e.mp4",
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
| `video` | string | yes | URL of an H.264 or HEVC video, at most 200 MB. Input must have at least 2 frames and 1 fps, a short side of at least 480 pixels, a long side at most 7680 and short side at most 4320 pixels. Maximum frames: 2401 for…  |
| `resolution` | string |  | Target output resolution. one of: `1080p`, `4k`, `8k`; default `"1080p"` |

## Details

LTX 2.5 Upscale by Lightricks upscales a video to 1080p, 4K, or 8K. The output keeps the input audio in stereo and rounds the frame rate to a whole number.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | H.264 or HEVC, at most 200 MB, at least 2 frames and 1 fps. Short side 480–4320 px, long side at most 7680 px. |
| `resolution` | `1080p` / `4k` / `8k` | `1080p` | Target output resolution. |

Maximum input length by target: 2,401 frames for 1080p, 601 frames for 4K, 241 frames for 8K.

### Billing

Per second of input video, by target resolution.

| Input | 1080p | 4K | 8K |
|---|---|---|---|
| per second | $0.08 | $0.30 | $1.20 |
| 5s | $0.40 | $1.50 | $6.00 |

Failed runs are not charged.

### Also on SandBase

Other video upscalers: [`topaz/upscale/video`](../../topaz/upscale/video.md), [`bytedance/seedvr/upscale/video`](../../bytedance/seedvr/upscale/video.md), [`bria/video/increase-resolution`](../../bria/video/increase-resolution.md).

---
Machine-readable: [`catalog/models/lightricks/ltx-2.5/upscale.json`](../../../../catalog/models/lightricks/ltx-2.5/upscale.json) · Store page: https://www.sandbase.ai/model/lightricks/ltx-2.5/upscale
