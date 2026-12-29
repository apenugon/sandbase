# Wan 2.5 Image to Video API: pricing, parameters and code examples

`alibaba/wan/2.5/image-to-video` · video generation model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/alibaba.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Fwan%2F2.5%2Fimage-to-video#inspect)

**Price:** $0.25–$1.5 per run in these examples (actual price may fall outside this range) · **Modes:** async

Wan 2.5 by Alibaba - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion, camera movement, and optional audio generation.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=5, resolution="480p" | 0.25 |
| duration=5, resolution="720p" | 0.5 |
| duration=5, resolution="1080p" | 0.75 |
| duration=10, resolution="480p" | 0.5 |
| duration=10, resolution="720p" | 1 |
| duration=10, resolution="1080p" | 1.5 |

Formula: `(params.resolution ?? "720p") == "1080p" ? (params.duration ?? 5) * 0.15 : (params.resolution ?? "720p") == "720p" ? (params.duration ?? 5) * 0.10 : (params.duration ?? 5) * 0.05`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.5%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Fwan%2F2.5%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/wan/2.5/image-to-video", "image": "https://static.sandbase.ai/examples/307c1d7d-e78c-4a77-a6a5-1c6acba658c8/input/92e17c0c-edf0-478e-a3b4-c4dbaff2d415.jpg", "prompt": "The white dragon warrior stands still, eyes full of determination and strength. The camera slowly moves closer or circles around the warrior, highlighting the powerful presence and heroic spirit of the character."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/wan/2.5/image-to-video', {'image': 'https://static.sandbase.ai/examples/307c1d7d-e78c-4a77-a6a5-1c6acba658c8/input/92e17c0c-edf0-478e-a3b4-c4dbaff2d415.jpg', 'prompt': 'The white dragon warrior stands still, eyes full of determination and strength. The camera slowly moves closer or circles around the warrior, highlighting the powerful presence and heroic spirit of the character.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba/wan/2.5/image-to-video", {
  "image": "https://static.sandbase.ai/examples/307c1d7d-e78c-4a77-a6a5-1c6acba658c8/input/92e17c0c-edf0-478e-a3b4-c4dbaff2d415.jpg",
  "prompt": "The white dragon warrior stands still, eyes full of determination and strength. The camera slowly moves closer or circles around the warrior, highlighting the powerful presence and heroic spirit of the character."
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
	result, err := c.Run(ctx, "alibaba/wan/2.5/image-to-video", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/307c1d7d-e78c-4a77-a6a5-1c6acba658c8/input/92e17c0c-edf0-478e-a3b4-c4dbaff2d415.jpg",
		"prompt": "The white dragon warrior stands still, eyes full of determination and strength. The camera slowly moves closer or circles around the warrior, highlighting the powerful presence and heroic spirit of the character.",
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
| `audio` | string |  | URL of the audio to use as the background music. Must be publicly accessible. Limit handling: If the audio duration exceeds the duration value (5 or 10 seconds), the audio is truncated to the first 5 or 10 seconds, and…  |
| `image` | string | yes | URL of the image to use as the first frame. Must be publicly accessible or base64 data URI.  |
| `prompt` | string | yes | The text prompt describing the desired video motion. Max 800 characters.  |
| `duration` | integer |  | Duration of the generated video in seconds. Choose between 5 or 10 seconds. one of: `5`, `10`; default `5` |
| `resolution` | string |  | Video resolution. Valid values: 480p, 720p, 1080p one of: `480p`, `720p`, `1080p`; default `"720p"` |

## Details

Wan 2.5 image-to-video: animate a picture into a 5 or 10 second clip, optionally driven by an audio track.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image` | image URL, required | — | First frame. JPEG, PNG, or WebP URL. |
| `audio` | audio URL | — | Optional WAV/MP3 URL that drives speech or rhythm. |
| `resolution` | `480p` / `720p` / `1080p` | `720p` | Sets the per-second rate. |
| `duration` | 5 / 10 | 5 | Output length in seconds. |
| `seed` | integer | random | Fix it to compare prompt changes. |

### Billing

You pay for output seconds: $0.05 at 480p, $0.10 at 720p, and $0.15 at 1080p. Input images and audio are not metered.

| Output | 480p | 720p | 1080p |
|---|---|---|---|
| 5s (default) | $0.25 | $0.50 | $0.75 |
| 10s | $0.50 | $1.00 | $1.50 |

Failed runs are not charged.

### Prompting

- Describe the motion and camera, not what is already in the picture.

### Limits

- Durations are 5 or 10 seconds only.

### Also on SandBase

Other Wan 2.5 endpoints: [`alibaba/wan/2.5/text-to-video`](text-to-video.md), [`alibaba/wan/2.5/text-to-image`](text-to-image.md), [`alibaba/wan/2.5/image-to-image`](image-to-image.md), [`alibaba/wan/2.7/image-to-video`](../2.7/image-to-video.md) (newer).

---
Machine-readable: [`catalog/models/alibaba/wan/2.5/image-to-video.json`](../../../../../catalog/models/alibaba/wan/2.5/image-to-video.json) · Store page: https://www.sandbase.ai/model/alibaba/wan/2.5/image-to-video
