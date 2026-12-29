# HeyGen Lipsync Speed API: pricing, parameters and code examples

`heygen/lipsync/speed` · video generation model · HeyGen · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/heygen.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=heygen%2Flipsync%2Fspeed#inspect)

**Price:** variable (reference: $0.25) · **Modes:** async

HeyGen v3 Lipsync (speed) replaces the speech in a video and re-syncs the speaker's lips to the new audio.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 5.0) * 0.05`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Flipsync%2Fspeed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=heygen%2Flipsync%2Fspeed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "heygen/lipsync/speed", "audio": "https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/a3934ad5-5119-4370-af54-46fa9b7c78fc.mp3", "video": "https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/e707ebac-4cf5-4c73-8ce1-f159ca1919e3.mp4"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('heygen/lipsync/speed', {'audio': 'https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/a3934ad5-5119-4370-af54-46fa9b7c78fc.mp3', 'video': 'https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/e707ebac-4cf5-4c73-8ce1-f159ca1919e3.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("heygen/lipsync/speed", {
  "audio": "https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/a3934ad5-5119-4370-af54-46fa9b7c78fc.mp3",
  "video": "https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/e707ebac-4cf5-4c73-8ce1-f159ca1919e3.mp4"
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
	result, err := c.Run(ctx, "heygen/lipsync/speed", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/a3934ad5-5119-4370-af54-46fa9b7c78fc.mp3",
		"video": "https://static.sandbase.ai/examples/9b13681f-6405-4dbd-a183-2a0fddbabd85/input/e707ebac-4cf5-4c73-8ce1-f159ca1919e3.mp4",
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
| `audio` | string | yes | Input audio URL.  |
| `video` | string | yes | Input video URL.  |
| `end_time` | number |  | End time (seconds) for partial lipsync. range 0– |
| `start_time` | number |  | Start time (seconds) for partial lipsync. range 0– |
| `enable_caption` | boolean |  | Burn in captions. default `false` |
| `disable_music_track` | boolean |  | Remove background music from the source video. default `false` |
| `enable_dynamic_duration` | boolean |  | Allow the video length to follow the new audio. default `true` |
| `enable_speech_enhancement` | boolean |  | Enhance the replacement audio. default `false` |

## Details

HeyGen Lipsync (speed) replaces the speech in a video and re-syncs the speaker's lips to new audio. Speed is faster and cheaper.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL, required | — | Video with the speaker. |
| `audio` | audio URL, required | — | New speech. |
| `disable_music_track` | boolean | false | Drop background music. |
| `enable_caption` | boolean | false | Burn in captions. |
| `enable_dynamic_duration` | boolean | true | Adjust video length to the new audio. |
| `enable_speech_enhancement` | boolean | false | Clean up the new speech. |
| `end_time` | number | — | Optional end of the section. |
| `start_time` | number | — | Optional start of the section to sync (seconds). |

### Billing

$0.05 per output second. The quote before submission assumes 5 seconds.

| Output | Price |
|---|---|
| 5s | $0.25 |
| 30s | $1.50 |
| 60s | $3.00 |

Failed runs are not charged.

### Also on SandBase

Related: [`heygen/lipsync/precision`](precision.md), [`sync/lipsync/3.0/video-to-video`](../../sync/lipsync/3.0/video-to-video.md).

---
Machine-readable: [`catalog/models/heygen/lipsync/speed.json`](../../../../catalog/models/heygen/lipsync/speed.json) · Store page: https://www.sandbase.ai/model/heygen/lipsync/speed
