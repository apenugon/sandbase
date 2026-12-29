# PixVerse C1 Reference to Video API: pricing, parameters and code examples

`pixverse/c1/reference-to-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/pixverse.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fc1%2Freference-to-video#inspect)

**Price:** $0.03–$1.8 per run in these examples (actual price may fall outside this range) · **Modes:** async

PixVerse C1 reference-to-video generates a 1 to 15 second clip from up to 7 named reference images that you cite in the prompt with @name, at 360p to 1080p, with optional generated audio.

## Pricing

- Depends on parameters (`params.duration`, `params.generate_audio_switch`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=1, generate_audio_switch=false, resolution="360p" | 0.03 |
| duration=1, generate_audio_switch=false, resolution="540p" | 0.04 |
| duration=1, generate_audio_switch=false, resolution="720p" | 0.05 |
| duration=1, generate_audio_switch=false, resolution="1080p" | 0.095 |
| duration=1, generate_audio_switch=true, resolution="360p" | 0.04 |
| duration=1, generate_audio_switch=true, resolution="540p" | 0.05 |
| duration=1, generate_audio_switch=true, resolution="720p" | 0.065 |
| duration=1, generate_audio_switch=true, resolution="1080p" | 0.12 |
| duration=5, generate_audio_switch=false, resolution="360p" | 0.15 |
| duration=5, generate_audio_switch=false, resolution="540p" | 0.2 |
| duration=5, generate_audio_switch=false, resolution="720p" | 0.25 |
| duration=5, generate_audio_switch=false, resolution="1080p" | 0.475 |
| duration=5, generate_audio_switch=true, resolution="360p" | 0.2 |
| duration=5, generate_audio_switch=true, resolution="540p" | 0.25 |
| duration=5, generate_audio_switch=true, resolution="720p" | 0.325 |
| duration=5, generate_audio_switch=true, resolution="1080p" | 0.6 |
| duration=15, generate_audio_switch=false, resolution="360p" | 0.45 |
| duration=15, generate_audio_switch=false, resolution="540p" | 0.6 |
| duration=15, generate_audio_switch=false, resolution="720p" | 0.75 |
| duration=15, generate_audio_switch=false, resolution="1080p" | 1.425 |
| duration=15, generate_audio_switch=true, resolution="360p" | 0.6 |
| duration=15, generate_audio_switch=true, resolution="540p" | 0.75 |
| duration=15, generate_audio_switch=true, resolution="720p" | 0.975 |
| duration=15, generate_audio_switch=true, resolution="1080p" | 1.8 |

Formula: see the JSON record.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fc1%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fc1%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/c1/reference-to-video", "aspect_ratio": "16:9", "image_references": [{"image_url": "https://static.sandbase.ai/examples/pixverse/v6/image-to-video/output_url_0.png", "ref_name": "warrior", "type": "subject"}], "prompt": "@warrior walks out of a blizzard onto a frozen lake, cape whipping in the wind, wide shot"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/c1/reference-to-video', {'aspect_ratio': '16:9', 'image_references': [{'image_url': 'https://static.sandbase.ai/examples/pixverse/v6/image-to-video/output_url_0.png', 'ref_name': 'warrior', 'type': 'subject'}], 'prompt': '@warrior walks out of a blizzard onto a frozen lake, cape whipping in the wind, wide shot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/c1/reference-to-video", {
  "aspect_ratio": "16:9",
  "image_references": [
    {
      "image_url": "https://static.sandbase.ai/examples/pixverse/v6/image-to-video/output_url_0.png",
      "ref_name": "warrior",
      "type": "subject"
    }
  ],
  "prompt": "@warrior walks out of a blizzard onto a frozen lake, cape whipping in the wind, wide shot"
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
	result, err := c.Run(ctx, "pixverse/c1/reference-to-video", sandbase.Params{
		"aspect_ratio": "16:9",
		"image_references": []any{map[string]any{
			"image_url": "https://static.sandbase.ai/examples/pixverse/v6/image-to-video/output_url_0.png",
			"ref_name": "warrior",
			"type": "subject",
		}},
		"prompt": "@warrior walks out of a blizzard onto a frozen lake, cape whipping in the wind, wide shot",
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
| `seed` | integer |  | The same seed and the same prompt given to the same version of the model will output the same video every time.  |
| `prompt` | string | yes | The prompt for the reference-to-video generation. Use @ref_name to refer to uploaded references.  |
| `duration` | integer |  | The duration of the generated video in seconds (1-15) default `5`; range 1–15 |
| `resolution` | string |  | The resolution of the generated video one of: `360p`, `540p`, `720p`, `1080p`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `21:9`, `16:9`, `3:2`, `4:3`, `1:1`, `3:4`, `2:3`, `9:16`; default `"16:9"` |
| `image_references` | array | yes | List of reference images with type and name. Use @ref_name in the prompt to refer to each reference.  |
| `generate_audio_switch` | boolean |  | Enable audio generation (BGM, SFX, dialogue) default `false` |

## Details

PixVerse C1 reference-to-video generates a 1 to 15 second clip from up to 7 named reference images that you cite in the prompt with @name, at 360p to 1080p, with optional generated audio.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `image_references` | array, required | — | 1–7 objects `{image_url, ref_name, type}`; cite each as `@ref_name` in the prompt. |
| `resolution` | `360p` / `540p` / `720p` / `1080p` | `720p` | Sets the price tier. |
| `duration` | integer 1–15 | 5 | Output length in seconds. |
| `aspect_ratio` | `21:9` / `16:9` / `3:2` / `4:3` / `1:1` / `3:4` / `2:3` / `9:16` | `16:9` | Output frame shape. |
| `generate_audio_switch` | boolean | false | Generate audio with the video. |
| `seed` | integer | random | Fix it to compare prompt changes. |
### Billing
You pay per output second; the rate depends on resolution and whether audio is on:
| Output | 360p | 540p | 720p | 1080p |
|---|---|---|---|---|
| 5s (default) | $0.15 | $0.20 | $0.25 | $0.475 |
| 10s | $0.30 | $0.40 | $0.50 | $0.95 |
| 5s with audio | $0.20 | $0.25 | $0.325 | $0.60 |
Failed runs are not charged.
### Prompting
- Give each reference a short `ref_name` and cite it in the prompt, e.g. `@dog runs across @room`.
### Also on SandBase
Related: [`pixverse/c1/image-to-video`](image-to-video.md), [`pixverse/c1/text-to-video`](text-to-video.md), [`pixverse/c1/transition`](transition.md), [`pixverse/v6/image-to-video`](../v6/image-to-video.md), [`pixverse/v6/text-to-video`](../v6/text-to-video.md).

---
Machine-readable: [`catalog/models/pixverse/c1/reference-to-video.json`](../../../../catalog/models/pixverse/c1/reference-to-video.json) · Store page: https://www.sandbase.ai/model/pixverse/c1/reference-to-video
