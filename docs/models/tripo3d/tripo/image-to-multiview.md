# Tripo Image to Multiview API: pricing, parameters and code examples

`tripo3d/tripo/image-to-multiview` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fimage-to-multiview#inspect)

**Price:** $0.1 per call · **Modes:** async

Tripo Image to Multiview generates front, left, back and right views of an object from one image, ready for multiview-to-3D.

## Pricing

- **$0.1 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fimage-to-multiview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fimage-to-multiview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/image-to-multiview", "image": "https://static.sandbase.ai/examples/a0f0ff78-8ebc-45f7-a676-ff0aeaf9aac0/input/d5fc9bf9-9eab-486a-8615-82d785011e08.jpg"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/image-to-multiview', {'image': 'https://static.sandbase.ai/examples/a0f0ff78-8ebc-45f7-a676-ff0aeaf9aac0/input/d5fc9bf9-9eab-486a-8615-82d785011e08.jpg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/image-to-multiview", {
  "image": "https://static.sandbase.ai/examples/a0f0ff78-8ebc-45f7-a676-ff0aeaf9aac0/input/d5fc9bf9-9eab-486a-8615-82d785011e08.jpg"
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
	result, err := c.Run(ctx, "tripo3d/tripo/image-to-multiview", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/a0f0ff78-8ebc-45f7-a676-ff0aeaf9aac0/input/d5fc9bf9-9eab-486a-8615-82d785011e08.jpg",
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
| `image` | string | yes | Input image; the subject should stand out from a clean background.  |

## Details

Tripo Image to Multiview generates front, left, back and right views of an object from one image, ready for multiview-to-3D.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image; the subject should stand out from a clean background. |
### Output
- `url`: Front view image.
- `left_view`: Left view image.
- `back_view`: Back view image.
- `right_view`: Right view image.
### Billing
$0.10 per request (4 views).
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/image-to-multiview.json`](../../../../catalog/models/tripo3d/tripo/image-to-multiview.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/image-to-multiview
