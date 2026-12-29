# Vidu Q2 Video Extension Pro API: pricing, parameters and code examples

`vidu/q2/video-extension/pro` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/vidu.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vidu%2Fq2%2Fvideo-extension%2Fpro#inspect)

**Price:** $0.15–$0.805 per run in these examples (actual price may fall outside this range) · **Modes:** async

Vidu Q2 Pro video extension continues an existing video for 2 to 7 seconds at 720p or 1080p, optionally guided by a text prompt.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=2, resolution="720p" | 0.15 |
| duration=2, resolution="1080p" | 0.43 |
| duration=3, resolution="720p" | 0.225 |
| duration=3, resolution="1080p" | 0.505 |
| duration=4, resolution="720p" | 0.3 |
| duration=4, resolution="1080p" | 0.58 |
| duration=5, resolution="720p" | 0.375 |
| duration=5, resolution="1080p" | 0.655 |
| duration=6, resolution="720p" | 0.45 |
| duration=6, resolution="1080p" | 0.73 |
| duration=7, resolution="720p" | 0.525 |
| duration=7, resolution="1080p" | 0.805 |

Formula: `(params.resolution ?? "720p") == "1080p" ? 0.28 + (params.duration ?? 4) * 0.075 : (params.duration ?? 4) * 0.075`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vidu%2Fq2%2Fvideo-extension%2Fpro#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vidu%2Fq2%2Fvideo-extension%2Fpro#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q2/video-extension/pro", "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot", "video": "https://static.sandbase.ai/examples/shengshu/vidu/q2/video-extension/pro/output_url_0.mp4"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q2/video-extension/pro', {'prompt': 'A red fox runs through a snowy forest at sunrise, cinematic tracking shot', 'video': 'https://static.sandbase.ai/examples/shengshu/vidu/q2/video-extension/pro/output_url_0.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vidu/q2/video-extension/pro", {
  "prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
  "video": "https://static.sandbase.ai/examples/shengshu/vidu/q2/video-extension/pro/output_url_0.mp4"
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
	result, err := c.Run(ctx, "vidu/q2/video-extension/pro", sandbase.Params{
		"prompt": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
		"video": "https://static.sandbase.ai/examples/shengshu/vidu/q2/video-extension/pro/output_url_0.mp4",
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
| `seed` | integer |  | Random seed for reproducibility. If None, a random seed is chosen.  |
| `video` | string | yes | URL of the video to extend  |
| `prompt` | string | yes | text prompt to guide the video extension  |
| `duration` | integer |  | Duration of the extension in seconds one of: `2`, `3`, `4`, `5`, `6`, `7`; default `4` |
| `resolution` | string |  | Output video resolution one of: `720p`, `1080p`; default `"720p"` |

## Details

Vidu Q2 Pro video extension continues an existing video for 2 to 7 seconds at 720p or 1080p, optionally guided by a text prompt.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `video` | video URL, required | — | Input video URL. |
| `resolution` | `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | `2` / `3` / `4` / `5` / `6` / `7` | 4 | Output length in seconds. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per clip; the price depends on resolution and duration:
| Duration | 720p | 1080p |
|---|---|---|
| 2s | $0.15 | $0.43 |
| 4s (default) | $0.30 | $0.58 |
| 7s | $0.525 | $0.805 |
Failed runs are not charged.
### Prompting
- Describe what happens next, not the whole video again.
### Also on SandBase
Related: [`vidu/q2/image-to-video/pro`](../image-to-video/pro.md), [`vidu/q2/image-to-video/turbo`](../image-to-video/turbo.md), [`vidu/q2/reference-to-image`](../reference-to-image.md), [`vidu/q4/image-to-video`](../../q4/image-to-video.md), [`vidu/q3/text-to-video`](../../q3/text-to-video.md).

---
Machine-readable: [`catalog/models/vidu/q2/video-extension/pro.json`](../../../../../catalog/models/vidu/q2/video-extension/pro.json) · Store page: https://www.sandbase.ai/model/vidu/q2/video-extension/pro
