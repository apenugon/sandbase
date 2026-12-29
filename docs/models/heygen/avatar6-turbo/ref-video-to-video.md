# HeyGen Avatar 6 Turbo Reference Video to Video API: pricing, parameters and code examples

`heygen/avatar6-turbo/ref-video-to-video` · video generation model · HeyGen · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/heygen.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6-turbo%2Fref-video-to-video#inspect)

**Price:** variable (reference: $0.3) · **Modes:** async

HeyGen Avatar 6 Turbo by HeyGen animates an illustrated or animated character from a reference video, lip-synced to speech audio. Turbo is the faster, lower-cost tier.

## Pricing

- Depends on parameters (`params.audio`, `params.resolution`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 5.0) * ((params.resolution ?? "1080p") == "2k" ? 0.0875 : 0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Favatar6-turbo%2Fref-video-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Favatar6-turbo%2Fref-video-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "heygen/avatar6-turbo/ref-video-to-video", "audio": "https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/ffba4ee9-a398-41a0-b820-b2dc6d9f0a12.mp3", "video": "https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/9c450085-319b-4db7-aaef-ecabfb3ce51b.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('heygen/avatar6-turbo/ref-video-to-video', {'audio': 'https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/ffba4ee9-a398-41a0-b820-b2dc6d9f0a12.mp3', 'video': 'https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/9c450085-319b-4db7-aaef-ecabfb3ce51b.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("heygen/avatar6-turbo/ref-video-to-video", {
  "audio": "https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/ffba4ee9-a398-41a0-b820-b2dc6d9f0a12.mp3",
  "video": "https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/9c450085-319b-4db7-aaef-ecabfb3ce51b.mp4"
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
	result, err := c.Run(ctx, "heygen/avatar6-turbo/ref-video-to-video", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/ffba4ee9-a398-41a0-b820-b2dc6d9f0a12.mp3",
		"video": "https://static.sandbase.ai/examples/c0fcc21b-8d8c-4b08-9fa2-3eaec184e214/input/9c450085-319b-4db7-aaef-ecabfb3ce51b.mp4",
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
| `audio` | string | yes | Speech audio, file or URL. It sets the video length.  |
| `image` | string |  | Optional photo of the same character, file or URL.  |
| `video` | string | yes | Reference video of an animated or illustrated character, file or URL. Videos of real people are not supported.  |
| `resolution` | string |  | Output resolution; 2k is billed at a higher per-second rate. one of: `1080p`, `2k`; default `"1080p"` |
| `motion_prompt` | string |  | Optional direction for the avatar's motion and expression.  |
| `motion_expressiveness` | string |  | less gives fewer, smaller gestures and calmer expressions. one of: `default`, `less`; default `"default"` |

## Details

HeyGen Avatar 6 Turbo animates an illustrated or animated character from a reference video, lip-synced to a speech track. Turbo is the faster, lower-cost tier.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | Animated or illustrated character only. |
| `audio` | audio file or URL, required | — | Sets the video length. |
| `image` | image file or URL | — | Optional extra reference. |
| `motion_prompt` | string | — | Direction for motion and expression. |
| `motion_expressiveness` | `default` / `less` | `default` | `less` for calmer motion. |
| `resolution` | `1080p` / `2k` | `1080p` | Sets the per-second rate. |
### Billing
$0.06 per output second at 1080p, $0.0875 at 2k. Length follows the speech audio; the quote before submission assumes 5 seconds.
| Output | 1080p | 2k |
|---|---|---|
| 10s | $0.60 | $0.875 |
| 60s | $3.60 | $5.25 |
Failed runs are not charged.
### Also on SandBase
Related: [`heygen/avatar6-turbo/image-to-video`](image-to-video.md), [`heygen/avatar6-turbo/identity-to-video`](identity-to-video.md), [`heygen/avatar5/digital-twin`](../avatar5/digital-twin.md).

---
Machine-readable: [`catalog/models/heygen/avatar6-turbo/ref-video-to-video.json`](../../../../catalog/models/heygen/avatar6-turbo/ref-video-to-video.json) · Store page: https://www.sandbase.ai/model/heygen/avatar6-turbo/ref-video-to-video
