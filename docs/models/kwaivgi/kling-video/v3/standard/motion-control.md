# Kling V3 Standard Motion Control API: pricing, parameters and code examples

`kwaivgi/kling-video/v3/standard/motion-control` · video generation model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fv3%2Fstandard%2Fmotion-control#inspect)

**Price:** variable (reference: $0.63) · **Modes:** async

Kling V3 Standard Motion Control by Kuaishou transfers the motion, expressions, and camera movement of a reference video onto the character in an image, producing a 720p video up to 30 seconds.

## Pricing

- Depends on parameters (`params.video`).

Formula: `(media_duration(params.video) ?? 30.0) * 0.126`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv3%2Fstandard%2Fmotion-control#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fv3%2Fstandard%2Fmotion-control#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/v3/standard/motion-control", "image": "https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/6636801e-5178-4cc0-bf52-f75f3ec82d05.png", "prompt": "An man dancing", "video": "https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/b284089a-8264-4863-a3b1-3aecb37e4db8.mp4"}'
```

**Python** ([sdk/python](../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/v3/standard/motion-control', {'image': 'https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/6636801e-5178-4cc0-bf52-f75f3ec82d05.png', 'prompt': 'An man dancing', 'video': 'https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/b284089a-8264-4863-a3b1-3aecb37e4db8.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/v3/standard/motion-control", {
  "image": "https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/6636801e-5178-4cc0-bf52-f75f3ec82d05.png",
  "prompt": "An man dancing",
  "video": "https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/b284089a-8264-4863-a3b1-3aecb37e4db8.mp4"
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/v3/standard/motion-control", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/6636801e-5178-4cc0-bf52-f75f3ec82d05.png",
		"prompt": "An man dancing",
		"video": "https://static.sandbase.ai/examples/c1db68ea-7172-405b-8987-c7dcefab1504/input/b284089a-8264-4863-a3b1-3aecb37e4db8.mp4",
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
| `image` | string | yes | Reference image URL. The characters, backgrounds, and other elements in the generated video are based on this reference image. Characters should have clear body proportions, avoid occlusion, and occupy more than 5% of…  |
| `video` | string | yes | Reference video URL. The character actions in the generated video will be consistent with this reference video. Should contain a realistic style character with entire body or upper body visible, including head, without…  |
| `prompt` | string |  | Prompt  |
| `keep_original_sound` | boolean |  | Whether to keep the original sound from the reference video. default `true` |
| `character_orientation` | string |  | Controls whether the output character's orientation matches the reference image or video. 'video': orientation matches reference video - better for complex motions (max 30s). 'image': orientation matches reference… one of: `image`, `video` |

## Details

Kling V3 Standard motion control: make the character in `image` perform the moves of a reference `video`, with body, hands, and expression following the source.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string | — | Optional scene and style direction. |
| `image` | image URL, required | — | Character to animate. JPEG, PNG, or WebP URL. |
| `video` | video URL, required | — | Reference video that supplies the motion. |
| `keep_original_sound` | boolean | true | Keep the reference video's audio track. |
| `character_orientation` | `image` / `video` | — | `video` follows the reference video's orientation (better for complex moves, up to 30s); `image` follows the image (better for camera moves, up to 10s). |

### Billing

You pay $0.126 per second of the reference video. The quote before submission assumes 30 seconds; the final charge uses the measured length.

| Reference video | Price |
|---|---|
| 5s reference | $0.63 |
| 10s reference | $1.26 |
| 30s reference | $3.78 |

Failed runs are not charged.

### Prompting

- Use a character image whose framing matches the person in the video.
- Pick `character_orientation` by what matters more: complex moves (`video`) or camera moves (`image`).

### Limits

- Up to 30 seconds with `character_orientation: video`, 10 seconds with `image`.

### Also on SandBase

Other Kling V3 Standard endpoints and tiers: [`kwaivgi/kling-video/v3/standard/text-to-video`](text-to-video.md), [`kwaivgi/kling-video/v3/standard/image-to-video`](image-to-video.md), [`kwaivgi/kling-video/v3/pro/motion-control`](../pro/motion-control.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/v3/standard/motion-control.json`](../../../../../../catalog/models/kwaivgi/kling-video/v3/standard/motion-control.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/v3/standard/motion-control
