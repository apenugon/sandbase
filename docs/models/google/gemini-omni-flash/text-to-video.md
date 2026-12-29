# Gemini Omni Flash Text to Video API: pricing, parameters and code examples

`google/gemini-omni-flash/text-to-video` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/google.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-omni-flash%2Ftext-to-video#inspect)

**Price:** $0.39–$1.3 per run in these examples (actual price may fall outside this range) · **Modes:** async

Gemini Omni Flash Text to Video by Google generates a 3 to 10 second clip with synchronized audio from a text prompt, in 16:9 or 9:16, with no resolution setting.

## Pricing

- Depends on parameters (`params.duration`).

| parameters | USD |
|---|---|
| duration=3 | 0.39 |
| duration=8 | 1.04 |
| duration=10 | 1.3 |

Formula: `(params.duration ?? 8) * 0.13`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2Ftext-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2Ftext-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-flash/text-to-video", "duration": 3, "prompt": "A paper boat drifts down a rain-soaked gutter, single continuous shot, no dialogue"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-omni-flash/text-to-video', {'duration': 3, 'prompt': 'A paper boat drifts down a rain-soaked gutter, single continuous shot, no dialogue'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/gemini-omni-flash/text-to-video", {
  "duration": 3,
  "prompt": "A paper boat drifts down a rain-soaked gutter, single continuous shot, no dialogue"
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
	result, err := c.Run(ctx, "google/gemini-omni-flash/text-to-video", sandbase.Params{
		"duration": 3,
		"prompt": "A paper boat drifts down a rain-soaked gutter, single continuous shot, no dialogue",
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
| `duration` | integer |  | The duration of the generated video, in seconds. default `8`; range 3–10 |
| `aspect_ratio` | string |  | The aspect ratio of the generated video. one of: `16:9`, `9:16`; default `"16:9"` |

## Details

Gemini Omni Flash generates a 3–10 second clip with synchronized audio from a written prompt. It is Google's Gemini-native video model, built for fast turnaround and strong prompt following.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Up to 20,000 characters. |
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |
| `duration` | integer 3–10 | 8 | Output length in seconds (3–10). |

### Billing

You pay $0.13 per output second.

| Output | Price |
|---|---|
| 3s | $0.39 |
| 8s (default) | $1.04 |
| 10s | $1.30 |

Failed runs are not charged.

### Prompting

- Describe subject, action, camera, and sound in plain sentences.
- Quote dialogue and name the speaker.

### Limits

- 16:9 or 9:16 only.

### Also on SandBase

Other Gemini Omni Flash endpoints: [`google/gemini-omni-flash/image-to-video`](image-to-video.md), [`google/gemini-omni-flash/reference-to-video`](reference-to-video.md), [`google/gemini-omni-flash/edit`](edit.md), [`google/gemini-omni-flash/1.1/text-to-video`](1.1/text-to-video.md) (newer).

---
Machine-readable: [`catalog/models/google/gemini-omni-flash/text-to-video.json`](../../../../catalog/models/google/gemini-omni-flash/text-to-video.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-flash/text-to-video
