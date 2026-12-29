# HeyGen Avatar 6 Image to Video API: pricing, parameters and code examples

`heygen/avatar6/image-to-video` · video generation model · HeyGen · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/heygen.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=heygen%2Favatar6%2Fimage-to-video#inspect)

**Price:** variable (reference: $0.6) · **Modes:** async

HeyGen Avatar 6 by HeyGen turns a photo of a person and a speech track into a lifelike talking video.

## Pricing

- Depends on parameters (`params.audio`, `params.resolution`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 5.0) * ((params.resolution ?? "1080p") == "2k" ? 0.145 : 0.12)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Favatar6%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Favatar6%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "heygen/avatar6/image-to-video", "audio": "https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/308b0021-b954-4662-99c0-3e4361a9d4b3.mp3", "image": "https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/b44adf4f-9be5-40b7-b609-b80f9c34c5c5.png"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('heygen/avatar6/image-to-video', {'audio': 'https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/308b0021-b954-4662-99c0-3e4361a9d4b3.mp3', 'image': 'https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/b44adf4f-9be5-40b7-b609-b80f9c34c5c5.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("heygen/avatar6/image-to-video", {
  "audio": "https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/308b0021-b954-4662-99c0-3e4361a9d4b3.mp3",
  "image": "https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/b44adf4f-9be5-40b7-b609-b80f9c34c5c5.png"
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
	result, err := c.Run(ctx, "heygen/avatar6/image-to-video", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/308b0021-b954-4662-99c0-3e4361a9d4b3.mp3",
		"image": "https://static.sandbase.ai/examples/c513a0f8-35ed-4b26-b71c-8390e059c30f/input/b44adf4f-9be5-40b7-b609-b80f9c34c5c5.png",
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
| `image` | string | yes | Photo of the person to animate, file or URL. The face should be clearly visible.  |
| `resolution` | string |  | Output resolution; 2k is billed at a higher per-second rate. one of: `1080p`, `2k`; default `"1080p"` |
| `motion_prompt` | string |  | Optional direction for the avatar's motion and expression.  |
| `motion_expressiveness` | string |  | less gives fewer, smaller gestures and calmer expressions. one of: `default`, `less`; default `"default"` |

## Details

HeyGen Avatar 6 turns one photo of a person and a speech track into a talking video with natural motion and lip-sync.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image file or URL, required | — | Front-facing photo. |
| `audio` | audio file or URL, required | — | Sets the video length. |
| `motion_prompt` | string | — | Direction for motion and expression. |
| `motion_expressiveness` | `default` / `less` | `default` | `less` for calmer motion. |
| `resolution` | `1080p` / `2k` | `1080p` | Sets the per-second rate. |
### Billing
$0.12 per output second at 1080p, $0.145 at 2k. Length follows the speech audio; the quote before submission assumes 5 seconds.
| Output | 1080p | 2k |
|---|---|---|
| 10s | $1.20 | $1.450 |
| 60s | $7.20 | $8.70 |
Failed runs are not charged.
### Also on SandBase
Related: [`heygen/avatar6/ref-video-to-video`](ref-video-to-video.md), [`heygen/avatar6/identity-to-video`](identity-to-video.md), [`heygen/avatar5/digital-twin`](../avatar5/digital-twin.md).

---
Machine-readable: [`catalog/models/heygen/avatar6/image-to-video.json`](../../../../catalog/models/heygen/avatar6/image-to-video.json) · Store page: https://www.sandbase.ai/model/heygen/avatar6/image-to-video
