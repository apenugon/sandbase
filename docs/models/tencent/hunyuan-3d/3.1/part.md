# Hunyuan 3D 3.1 Part Splitter API: pricing, parameters and code examples

`tencent/hunyuan-3d/3.1/part` · image generation model · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/tencent.md) · [Browse by type](../../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpart#inspect)

**Price:** $1 per call · **Modes:** async

Hunyuan 3D 3.1 Part by Tencent splits an FBX 3D model into its separate parts and returns one GLB with each part as its own mesh.

## Pricing

- **$1 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpart#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhunyuan-3d%2F3.1%2Fpart#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hunyuan-3d/3.1/part", "model_url": "https://static.sandbase.ai/examples/7d2e1d82-54bd-4f9b-8b71-ce0d445b1dc6/input/e2992cb8-8f2e-4f4f-9a4a-12cc18540e8c.fbx"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tencent/hunyuan-3d/3.1/part', {'model_url': 'https://static.sandbase.ai/examples/7d2e1d82-54bd-4f9b-8b71-ce0d445b1dc6/input/e2992cb8-8f2e-4f4f-9a4a-12cc18540e8c.fbx'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tencent/hunyuan-3d/3.1/part", {
  "model_url": "https://static.sandbase.ai/examples/7d2e1d82-54bd-4f9b-8b71-ce0d445b1dc6/input/e2992cb8-8f2e-4f4f-9a4a-12cc18540e8c.fbx"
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
	result, err := c.Run(ctx, "tencent/hunyuan-3d/3.1/part", sandbase.Params{
		"model_url": "https://static.sandbase.ai/examples/7d2e1d82-54bd-4f9b-8b71-ce0d445b1dc6/input/e2992cb8-8f2e-4f4f-9a4a-12cc18540e8c.fbx",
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
| `model_url` | string | yes | File or URL of the FBX model to split. FBX only, up to about 30,000 faces. AI-generated models work best.  |

## Details

Hunyuan 3D 3.1 Part by Tencent splits an FBX 3D model into its separate parts and returns one GLB with each part as its own mesh.
### Highlights
- Provides an image-to-3D part-generation pipeline.
- Uses P3-SAM for part detection and segmentation.
- Produces semantic features, part segments, and part bounding boxes.
- Uses X-Part to complete the detected components.
- Operates its part-analysis workflow on an input mesh.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `model_url` | string, required | — | File or URL of the FBX model to split. FBX only, up to about 30,000 faces. AI-generated models work best. |
### Output
- `url`: GLB containing the separated parts.
### Billing
$1.00 per request.
Failed runs are not charged.
### Also on SandBase
Other Tencent 3D endpoints: [`tencent/hunyuan-3d/3.0/image-to-3d`](../3.0/image-to-3d.md), [`tencent/hunyuan-3d/3.1/pro/image-to-3d`](pro/image-to-3d.md), [`tencent/hunyuan-3d/3.1/pro/text-to-3d`](pro/text-to-3d.md), [`tencent/hunyuan-3d/3.1/rapid/image-to-3d`](rapid/image-to-3d.md).

---
Machine-readable: [`catalog/models/tencent/hunyuan-3d/3.1/part.json`](../../../../../catalog/models/tencent/hunyuan-3d/3.1/part.json) · Store page: https://www.sandbase.ai/model/tencent/hunyuan-3d/3.1/part
