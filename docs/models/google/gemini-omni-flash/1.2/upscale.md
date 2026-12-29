# Gemini Omni Flash 1.2 Upscale API: pricing, parameters and code examples

`google/gemini-omni-flash/1.2/upscale` · video generation model · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/google.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-omni-flash%2F1.2%2Fupscale#inspect)

**Price:** variable (reference: $0.4095) · **Modes:** async

Gemini Omni Flash 1.2 Upscale raises an existing video of up to 15 seconds to 720p, 1080p, or 4K resolution.

## Pricing

- Depends on parameters (`params.resolution`, `params.video`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * ((params.resolution ?? '1080p') == '720p' ? 0.041 : (params.resolution ?? '1080p') == '1080p' ? 0.0819 : 0.1638)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2F1.2%2Fupscale#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-omni-flash%2F1.2%2Fupscale#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<video>` with a video URL accessible to the service. Use a clip of at most 15 seconds. The default target is 1080p. Choose a target above the source resolution.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-flash/1.2/upscale", "video": "<video>"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/gemini-omni-flash/1.2/upscale', {'video': '<video>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/gemini-omni-flash/1.2/upscale", {
  "video": "<video>"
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
	result, err := c.Run(ctx, "google/gemini-omni-flash/1.2/upscale", sandbase.Params{
		"video": "<video>",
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
| `video` | string |  | URL of the video to upscale. Must be at most 15 seconds long.  |
| `resolution` | string |  | The target resolution of the upscaled video. Must be higher than the source video's resolution. one of: `720p`, `1080p`, `4k`; default `"1080p"` |

## Details

Gemini Omni Flash 1.2 upscale: raise an existing clip of up to 15 seconds to 720p, 1080p, or 4K.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `video` | video URL | — | Source clip, up to 15 seconds. |
| `resolution` | `720p` / `1080p` / `4k` | `1080p` | Target resolution. Must be higher than the source resolution. Sets the per-second rate. |
### Billing
Billing is per second of video: $0.041 at 720p, $0.0819 at 1080p, $0.1638 at 4K. The quote before submission assumes a 5-second clip when the length is not known.
| Video length | 720p | 1080p | 4k |
|---|---|---|---|
| 5s video | $0.205 | $0.4095 | $0.819 |
| 10s video | $0.41 | $0.819 | $1.638 |
| 15s video | $0.615 | $1.2285 | $2.457 |
### Also on SandBase
Other Gemini Omni Flash 1.2 endpoints: [`google/gemini-omni-flash/1.2/text-to-video`](text-to-video.md), [`google/gemini-omni-flash/1.2/image-to-video`](image-to-video.md), [`google/gemini-omni-flash/1.2/reference-to-video`](reference-to-video.md), [`google/gemini-omni-flash/1.2/edit`](edit.md).

---
Machine-readable: [`catalog/models/google/gemini-omni-flash/1.2/upscale.json`](../../../../../catalog/models/google/gemini-omni-flash/1.2/upscale.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-flash/1.2/upscale
