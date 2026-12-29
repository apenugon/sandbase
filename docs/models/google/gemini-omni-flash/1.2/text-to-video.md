# Gemini Omni Flash 1.2 Text to Video API: pricing, parameters and code examples

`google/gemini-omni-flash/1.2/text-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/google.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-omni-flash%2F1.2%2Ftext-to-video#inspect)

**Price:** $0.069–$3.15 per run in these examples (actual price may fall outside this range) · **Modes:** async

Gemini Omni Flash 1.2 is Google's text-to-video model. Generate 3–15 second clips with synchronized audio from a written prompt, at 360p to 4K.

## Pricing

- Depends on parameters (`params.duration`, `params.resolution`).

| parameters | USD |
|---|---|
| duration=3, resolution="360p" | 0.069 |
| duration=3, resolution="720p" | 0.21 |
| duration=3, resolution="1080p" | 0.315 |
| duration=3, resolution="4k" | 0.63 |
| duration=8, resolution="360p" | 0.184 |
| duration=8, resolution="720p" | 0.56 |
| duration=8, resolution="1080p" | 0.84 |
| duration=8, resolution="4k" | 1.68 |
| duration=15, resolution="360p" | 0.345 |
| duration=15, resolution="720p" | 1.05 |
| duration=15, resolution="1080p" | 1.575 |
| duration=15, resolution="4k" | 3.15 |

Formula: `(params.duration ?? 8) * ((params.resolution ?? "720p") == "360p" ? 0.023 : (params.resolution ?? "720p") == "1080p" ? 0.105 : (params.resolution ?? "720p") == "4k" ? 0.21 : 0.07)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2F1.2%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2F1.2%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-flash/1.2/text-to-video", "aspect_ratio": "9:16", "duration": 6, "prompt": "Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: \"Mira, las nubes se están abriendo.\" The man laughs and answers: \"Valió la pena cada paso.\" Strong gusty wind, flapping jackets, distant ice cracking.", "resolution": "720p"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-omni-flash/1.2/text-to-video', {'aspect_ratio': '9:16', 'duration': 6, 'prompt': 'Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: "Mira, las nubes se están abriendo." The man laughs and answers: "Valió la pena cada paso." Strong gusty wind, flapping jackets, distant ice cracking.', 'resolution': '720p'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/gemini-omni-flash/1.2/text-to-video", {
  "aspect_ratio": "9:16",
  "duration": 6,
  "prompt": "Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: \"Mira, las nubes se están abriendo.\" The man laughs and answers: \"Valió la pena cada paso.\" Strong gusty wind, flapping jackets, distant ice cracking.",
  "resolution": "720p"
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
	result, err := c.Run(ctx, "google/gemini-omni-flash/1.2/text-to-video", sandbase.Params{
		"aspect_ratio": "9:16",
		"duration": 6,
		"prompt": "Vertical handheld shot of two trekkers in windbreakers at a glacial lake below three granite towers in Patagonia. The woman points at the peaks and says in Spanish: \"Mira, las nubes se están abriendo.\" The man laughs and answers: \"Valió la pena cada paso.\" Strong gusty wind, flapping jackets, distant ice cracking.",
		"resolution": "720p",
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
| `prompt` | string | yes | The text prompt describing the video you want to generate.  |
| `duration` | integer |  | The duration of the generated video, in seconds. default `8`; range 3–15 |
| `resolution` | string |  | The resolution of the generated video. one of: `360p`, `720p`, `1080p`, `4k`; default `"720p"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated video. one of: `16:9`, `9:16`; default `"16:9"` |

## Details

Gemini Omni Flash 1.2 generates a 3–15 second clip with synchronized audio from a written prompt. Compared with 1.1, it supports longer clips, follows references more closely, and costs less per second.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `resolution` | `360p` / `720p` / `1080p` / `4k` | `720p` | Sets the per-second rate. |
| `duration` | integer 3–15 | 8 | Output length in seconds. |
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |

### Billing

You pay for output seconds: $0.023 at 360p, $0.07 at 720p, $0.105 at 1080p, and $0.21 at 4K.

| Output | 360p | 720p | 1080p | 4k |
|---|---|---|---|---|
| 3s | $0.07 | $0.21 | $0.32 | $0.63 |
| 8s (default) | $0.18 | $0.56 | $0.84 | $1.68 |
| 10s | $0.23 | $0.70 | $1.05 | $2.10 |
| 15s | $0.34 | $1.05 | $1.57 | $3.15 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound in plain sentences.
- Quote dialogue and name the speaker.

### Limits

- 16:9 or 9:16 only.

### Also on SandBase

Other Gemini Omni Flash 1.2 endpoints: [`google/gemini-omni-flash/1.2/image-to-video`](image-to-video.md), [`google/gemini-omni-flash/1.2/reference-to-video`](reference-to-video.md), [`google/gemini-omni-flash/1.2/edit`](edit.md), [`google/gemini-omni-flash/1.1/text-to-video`](../1.1/text-to-video.md) (previous version).

---
Machine-readable: [`catalog/models/google/gemini-omni-flash/1.2/text-to-video.json`](../../../../../catalog/models/google/gemini-omni-flash/1.2/text-to-video.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-flash/1.2/text-to-video
