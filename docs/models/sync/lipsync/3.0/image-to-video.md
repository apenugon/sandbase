# Sync 3 Avatar Image to Video API: pricing, parameters and code examples

`sync/lipsync/3.0/image-to-video` · video generation model · Sync Labs · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/sync-labs.md) · [Browse by type](../../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sync%2Flipsync%2F3.0%2Fimage-to-video#inspect)

**Price:** variable (reference: $0.675) · **Modes:** async

Sync 3 animates the face in a still image so it speaks the provided audio; the output matches the audio length.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 5.0) * 0.135`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sync%2Flipsync%2F3.0%2Fimage-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sync%2Flipsync%2F3.0%2Fimage-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sync/lipsync/3.0/image-to-video", "audio": "https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/b3a8612b-d1e8-4efb-97c0-34d3cd05a581.wav", "image": "https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/0b00a2c7-affa-4bef-9e70-4f1526d9579a.png"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sync/lipsync/3.0/image-to-video', {'audio': 'https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/b3a8612b-d1e8-4efb-97c0-34d3cd05a581.wav', 'image': 'https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/0b00a2c7-affa-4bef-9e70-4f1526d9579a.png'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sync/lipsync/3.0/image-to-video", {
  "audio": "https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/b3a8612b-d1e8-4efb-97c0-34d3cd05a581.wav",
  "image": "https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/0b00a2c7-affa-4bef-9e70-4f1526d9579a.png"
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
	result, err := c.Run(ctx, "sync/lipsync/3.0/image-to-video", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/b3a8612b-d1e8-4efb-97c0-34d3cd05a581.wav",
		"image": "https://static.sandbase.ai/examples/561589e7-7f64-4b10-8636-6a598fd9b9b8/input/0b00a2c7-affa-4bef-9e70-4f1526d9579a.png",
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
| `image` | string | yes | Input image URL (face / character).  |

## Details

Sync 3 Avatar animates the face in a still image so it speaks the provided audio.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Face to animate. JPEG, PNG, or WebP URL. |
| `audio` | audio URL, required | — | Speech to sync. |

### Billing

$0.135 per output second. The quote before submission assumes 5 seconds; the final charge uses the measured length.

| Output | Price |
|---|---|
| 5s | $0.675 |
| 30s | $4.05 |
| 60s | $8.10 |

Failed runs are not charged.

### Also on SandBase

Related: [`sync/lipsync/3.0/video-to-video`](video-to-video.md).

---
Machine-readable: [`catalog/models/sync/lipsync/3.0/image-to-video.json`](../../../../../catalog/models/sync/lipsync/3.0/image-to-video.json) · Store page: https://www.sandbase.ai/model/sync/lipsync/3.0/image-to-video
