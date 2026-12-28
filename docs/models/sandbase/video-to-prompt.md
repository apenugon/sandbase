# Video to Prompt API: pricing, parameters and code examples

`sandbase/video-to-prompt` · data API · SandBase · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sandbase.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase%2Fvideo-to-prompt#inspect)

**Price:** $0.01 per run · **Modes:** sync

Watch a clip and write a text-to-video prompt for Sora, Veo, Kling or any model, with a negative prompt and a shot list.

## Pricing

- **$0.01 per run** (USD)
- Formula: `0.01`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase%2Fvideo-to-prompt#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase%2Fvideo-to-prompt#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/video-to-prompt", "video_url": "https://example.com/clip.mp4", "target": "veo"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase/video-to-prompt', {'video_url': 'https://example.com/clip.mp4', 'target': 'veo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase/video-to-prompt", {
  "video_url": "https://example.com/clip.mp4",
  "target": "veo"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "sandbase/video-to-prompt", sandbase.Params{
		"video_url": "https://example.com/clip.mp4",
		"target": "veo",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sandbase/video-to-prompt` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `video` | string |  | Base64 MP4, MOV or WebM (or a data URL), up to 20 MB. Send this, video_url or frames.  |
| `width` | integer |  | With frames: video width in pixels.  |
| `detail` | string |  | short or detailed (default). one of: `short`, `detailed` |
| `frames` | array |  | Instead of a video: 2 to 8 frames {image: base64 JPEG/PNG/WebP up to 300 kB, at: seconds}.  |
| `height` | integer |  | With frames: video height in pixels.  |
| `target` | string |  | general (default), sora, veo or kling. one of: `general`, `sora`, `veo`, `kling` |
| `duration` | number |  | With frames: clip length in seconds.  |
| `video_url` | string |  | Public https URL of an MP4, MOV or WebM up to 20 MB. The first 60 seconds are read.  |

## Details

Send a clip and get back a prompt that recreates it with a text-to-video model, plus a negative prompt and a shot list.

### Input

- `video_url`: a public https URL, or `video`: base64 MP4, MOV or WebM. Up to 20 MB; the first 60 seconds are read, with motion and camera moves.
- Or `frames`: 2 to 8 stills `{image, at}`, with optional `duration`, `width`, `height`.
- `target`: `general` (default), `sora`, `veo` or `kling`.
- `detail`: `short` or `detailed` (default).

### Example

```bash
curl https://api.sandbase.ai/v1/api/sandbase/video-to-prompt \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_url":"https://example.com/clip.mp4","target":"veo"}'
```

The answer is in `outputs[0].data`: `prompt`, `negative_prompt`, `shots`, `target`, `detail`, `source`, `model`.

### Price

$0.01 per call. Calls that fail (bad input, unreadable or refused video) are not charged.

Videos with nudity, sexual content or graphic violence are refused.

---
Machine-readable: [`catalog/models/sandbase/video-to-prompt.json`](../../../catalog/models/sandbase/video-to-prompt.json) · Store page: https://www.sandbase.ai/model/sandbase/video-to-prompt
