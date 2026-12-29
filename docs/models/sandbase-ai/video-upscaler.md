# Video Upscaler API: pricing, parameters and code examples

`sandbase-ai/video-upscaler` · video generation model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sandbase-ai-2.md) · [Browse by type](../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fvideo-upscaler#inspect)

**Price:** variable (reference: $0.249) · **Modes:** async

Video Upscaler by SandBase AI enlarges an input video by a scale factor from 1× to 8× (default 2×) and returns the higher-resolution clip.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`, `usage.height`, `usage.width`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * (((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) <= 1000000.0 ? 0.0222 : ((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) <= 2500000.0 ? 0.0498 : ((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) <= 5000000.0 ? 0.0885 : 0.1991)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fvideo-upscaler#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fvideo-upscaler#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/video-upscaler", "scale": 2, "video": "https://static.sandbase.ai/examples/3f111260-a596-4988-bd64-d0ce6ab26c18/input/d99ce6c8-ade9-460e-a08d-31a0d1f586a4.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/video-upscaler', {'scale': 2, 'video': 'https://static.sandbase.ai/examples/3f111260-a596-4988-bd64-d0ce6ab26c18/input/d99ce6c8-ade9-460e-a08d-31a0d1f586a4.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase-ai/video-upscaler", {
  "scale": 2,
  "video": "https://static.sandbase.ai/examples/3f111260-a596-4988-bd64-d0ce6ab26c18/input/d99ce6c8-ade9-460e-a08d-31a0d1f586a4.mp4"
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
	result, err := c.Run(ctx, "sandbase-ai/video-upscaler", sandbase.Params{
		"scale": 2,
		"video": "https://static.sandbase.ai/examples/3f111260-a596-4988-bd64-d0ce6ab26c18/input/d99ce6c8-ade9-460e-a08d-31a0d1f586a4.mp4",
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
| `scale` | number |  | The scale factor default `2`; range 1–8 |
| `video` | string |  | The URL of the video to upscale  |

---
Machine-readable: [`catalog/models/sandbase-ai/video-upscaler.json`](../../../catalog/models/sandbase-ai/video-upscaler.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/video-upscaler
