# Crystal Video Upscaler API: pricing, parameters and code examples

`clarityai/crystal-video-upscaler` · video generation model · ClarityAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/clarityai.md) · [Browse by type](../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=clarityai%2Fcrystal-video-upscaler#inspect)

**Price:** variable (reference: $1.037) · **Modes:** async

Crystal Video Upscaler by ClarityAI enlarges an input video by a chosen scale factor (default 2×), as long as the upscaled result stays within 5K resolution.

## Pricing

- Depends on parameters (`params.video`, `usage.duration`, `usage.fps`, `usage.height`, `usage.width`).

Formula: `(usage.duration ?? media_duration(params.video) ?? 5.0) * (((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) <= 1000000.0 ? 0.0922 : ((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) <= 2500000.0 ? 0.2074 : ((usage.width ?? 1920.0) * (usage.height ?? 1080.0)) <= 5000000.0 ? 0.3687 : 0.8295) * Math.ceil((usage.fps ?? 30.0) / 30.0)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=clarityai%2Fcrystal-video-upscaler#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=clarityai%2Fcrystal-video-upscaler#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarityai/crystal-video-upscaler", "scale_factor": 2, "video": "https://static.sandbase.ai/examples/db11180a-65a6-46b6-b12d-135cfcb5428f/input/dd70b287-08ea-4688-9ba7-b392ec9184bf.mp4"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clarityai/crystal-video-upscaler', {'scale_factor': 2, 'video': 'https://static.sandbase.ai/examples/db11180a-65a6-46b6-b12d-135cfcb5428f/input/dd70b287-08ea-4688-9ba7-b392ec9184bf.mp4'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("clarityai/crystal-video-upscaler", {
  "scale_factor": 2,
  "video": "https://static.sandbase.ai/examples/db11180a-65a6-46b6-b12d-135cfcb5428f/input/dd70b287-08ea-4688-9ba7-b392ec9184bf.mp4"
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
	result, err := c.Run(ctx, "clarityai/crystal-video-upscaler", sandbase.Params{
		"scale_factor": 2,
		"video": "https://static.sandbase.ai/examples/db11180a-65a6-46b6-b12d-135cfcb5428f/input/dd70b287-08ea-4688-9ba7-b392ec9184bf.mp4",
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
| `video` | string |  | URL to the input video.  |
| `scale_factor` | number |  | Scale factor. The scale factor must be chosen such that the upscaled video does not exceed 5K resolution. default `2`; range 1–200 |

---
Machine-readable: [`catalog/models/clarityai/crystal-video-upscaler.json`](../../../catalog/models/clarityai/crystal-video-upscaler.json) · Store page: https://www.sandbase.ai/model/clarityai/crystal-video-upscaler
