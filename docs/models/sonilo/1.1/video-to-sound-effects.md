# Sonilo 1.1 Video to Sound Effects API: pricing, parameters and code examples

`sonilo/1.1/video-to-sound-effects` · audio model · Sonilo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/sonilo.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sonilo%2F1.1%2Fvideo-to-sound-effects#inspect)

**Price:** variable (reference: $0.27) · **Modes:** async

Sonilo 1.1 Video to Sound Effects generates synchronized sound effects and foley that match the length of a video, scene by scene or from your own timed prompts.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`).

Formula: `Math.ceil(usage.duration ?? media_duration(params.video) ?? 600.0) * 0.009`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sonilo%2F1.1%2Fvideo-to-sound-effects#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sonilo%2F1.1%2Fvideo-to-sound-effects#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sonilo/1.1/video-to-sound-effects", "video": "https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sonilo/1.1/video-to-sound-effects', {'video': 'https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sonilo/1.1/video-to-sound-effects", {
  "video": "https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4"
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
	result, err := c.Run(ctx, "sonilo/1.1/video-to-sound-effects", sandbase.Params{
		"video": "https://static.sandbase.ai/examples/56915d66-d574-4c20-9341-77f78bf7605d/input/3ff9f8aa-dcf9-4284-b155-8e9a025e080a.mp4",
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
| `video` | string | yes | Video file or URL to add sound to. The generated audio matches the video length.  |
| `prompt` | string |  | Optional description of the sound for every scene. Leave empty to caption the video automatically.  |
| `segments` | array |  | Optional contiguous time ranges, each with its own sound description. Leave empty to split into scenes automatically.  |
| `output_format` | string |  | Audio file format. one of: `wav`, `mp3`, `aac`, `flac`; default `"aac"` |
| `keep_speech_vocal` | boolean |  | Keep the original video's speech and vocals and mix the generated sound under them; the rest of the original soundtrack is dropped. default `false` |

## Details

Sonilo 1.1 Video to Sound Effects adds synchronized sound effects and foley to a video, scene by scene or from timed prompts.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video file or URL, required | — | Video to add sound to. |
| `prompt` | string | — | Optional sound description for all scenes. |
| `keep_speech_vocal` | boolean | false | Keep the original speech and mix the new sound under it. |
| `output_format` | `wav` / `mp3` / `aac` / `flac` | `aac` | Output file format. |
| `segments` | array of objects | — | `{start, end, prompt}` ranges; first starts at 0, no gaps. |

### Output

| Field | Notes |
|---|---|
| `url` | Audio file, same length as the video. |
| `segments` | Segments used, with start, end, and sound tags. |

### Billing

$0.009 per started second of video. The quote uses the video length; the final charge uses the output length.

| Video length | Price |
|---|---|
| 10 s | $0.09 |
| 30 s | $0.27 |
| 120 s | $1.08 |

Failed runs are not charged.

### Prompting

- Use `segments` when different shots need different sounds.

### Also on SandBase

Related: [`sonilo/1.1/text-to-music`](text-to-music.md), [`sonilo/1.1/text-to-sound-effects`](text-to-sound-effects.md), [`sonilo/1.1/video-to-music`](video-to-music.md).

---
Machine-readable: [`catalog/models/sonilo/1.1/video-to-sound-effects.json`](../../../../catalog/models/sonilo/1.1/video-to-sound-effects.json) · Store page: https://www.sandbase.ai/model/sonilo/1.1/video-to-sound-effects
