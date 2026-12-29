# Seed Audio 1.5 Stem Separation API: pricing, parameters and code examples

`bytedance/seed-audio/1.5/stem-separation` · audio model · Bytedance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/bytedance.md) · [Browse by type](../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bytedance%2Fseed-audio%2F1.5%2Fstem-separation#inspect)

**Price:** variable (reference: $0.05) · **Modes:** async

Seed Audio 1.5 Stem Separation by ByteDance splits an audio recording into separate tracks such as vocals, sound effects, and background music, guided by a text prompt, and describes each returned track.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(media_duration(params.audio) ?? usage.duration ?? 60.0) / 60.0 * 0.05`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseed-audio%2F1.5%2Fstem-separation#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bytedance%2Fseed-audio%2F1.5%2Fstem-separation#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bytedance/seed-audio/1.5/stem-separation", "audio": "https://static.sandbase.ai/examples/194e5a57-f9c3-481a-ab69-87ffe4e149bb/input/aff7be17-3302-478d-b4e7-557c04a59124.mp3", "prompt": "Separate each speaker into its own track, then the rain and glass sound effects, then the jazz music. Name and describe each track."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bytedance/seed-audio/1.5/stem-separation', {'audio': 'https://static.sandbase.ai/examples/194e5a57-f9c3-481a-ab69-87ffe4e149bb/input/aff7be17-3302-478d-b4e7-557c04a59124.mp3', 'prompt': 'Separate each speaker into its own track, then the rain and glass sound effects, then the jazz music. Name and describe each track.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bytedance/seed-audio/1.5/stem-separation", {
  "audio": "https://static.sandbase.ai/examples/194e5a57-f9c3-481a-ab69-87ffe4e149bb/input/aff7be17-3302-478d-b4e7-557c04a59124.mp3",
  "prompt": "Separate each speaker into its own track, then the rain and glass sound effects, then the jazz music. Name and describe each track."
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
	result, err := c.Run(ctx, "bytedance/seed-audio/1.5/stem-separation", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/194e5a57-f9c3-481a-ab69-87ffe4e149bb/input/aff7be17-3302-478d-b4e7-557c04a59124.mp3",
		"prompt": "Separate each speaker into its own track, then the rain and glass sound effects, then the jazz music. Name and describe each track.",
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
| `audio` | string | yes | Audio to split into stems (wav or mp3, 2-360 s, up to 90 MB).  |
| `prompt` | string |  | Which tracks to separate and how to describe them. default `"Split this audio into separate tracks for vocals, sound effects, and background music, and provide the name and content description for each track."` |
| `sample_rate` | integer |  | Sample rate of the output audio in Hz. Leave unset for 44100 (48000 for ogg_opus, the only rate ogg_opus supports). one of: `8000`, `16000`, `24000`, `32000`, `44100`, `48000` |
| `output_format` | string |  | Output audio format. one of: `mp3`, `wav`, `pcm`, `ogg_opus`; default `"mp3"` |

## Details

Seed Audio 1.5 Stem Separation by ByteDance splits an audio recording into separate tracks such as vocals, sound effects, and background music, guided by a text prompt, and describes each returned track.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | file or URL, required | — | Input audio file or URL (wav/mp3, 2-360 s). |
| `prompt` | string | — | Text prompt. |
| `output_format` | `mp3` / `wav` / `pcm` / `ogg_opus` | `mp3` | Output audio format. |
| `sample_rate` | `8000` / `16000` / `24000` / `32000` / `44100` / `48000` | — | Output sample rate in Hz; unset means 44100 (48000 for ogg_opus). |

### Billing

$0.05 per minute of input audio, prorated by the second, regardless of how many tracks are returned. The estimate before the run assumes 1 minute if the audio length cannot be read.

| Input audio | Price |
| --- | --- |
| 30 s | $0.025 |
| 1 min | $0.05 |
| 6 min | $0.30 |

Failed runs are not charged.

### Prompting

- Name the tracks you want in the prompt, e.g. separate each speaker, or keep only vocals and background music.

### Also on SandBase

Related: [`bytedance/seed-audio/1.5/text-to-audio`](text-to-audio.md), [`bytedance/seed-audio/1.5/video-dubbing`](video-dubbing.md), [`bytedance/seed-audio/1.5/video-translation`](video-translation.md), [`bytedance/seed-audio/1.0`](../1.0.md), [`bytedance/seed-tts/3.0`](../../seed-tts/3.0.md).

---
Machine-readable: [`catalog/models/bytedance/seed-audio/1.5/stem-separation.json`](../../../../../catalog/models/bytedance/seed-audio/1.5/stem-separation.json) · Store page: https://www.sandbase.ai/model/bytedance/seed-audio/1.5/stem-separation
