# Ideogram 4.6 Layerize API: pricing, parameters and code examples

`ideogram/4.6/layerize` · image generation model · Ideogram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/ideogram.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ideogram%2F4.6%2Flayerize#inspect)

**Price:** $0.94 per run · **Modes:** async

Ideogram 4.6 Layerize splits a flat image into a rebuilt background and separate transparent layers that line up with the original, so posters, ads and product shots can be edited piece by piece.

## Pricing

- **$0.94 per run** (USD)
- Formula: `0.94`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ideogram%2F4.6%2Flayerize#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ideogram%2F4.6%2Flayerize#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<image>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ideogram/4.6/layerize", "image": "<image>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ideogram/4.6/layerize', {'image': '<image>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ideogram/4.6/layerize", {
  "image": "<image>"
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
	result, err := c.Run(ctx, "ideogram/4.6/layerize", sandbase.Params{
		"image": "<image>",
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
| `image` | string | yes | The flat image to split into layers. JPEG, PNG or WebP, up to 50 MB.  |
| `prompt` | string |  | The elements to separate into layers. Leave empty to let the model pick every distinct object.  |
| `resolution` | string |  | Resolution tier of the layers. auto lets the model choose. one of: `auto`, `1K`, `2K`; default `"auto"` |

## Details

Ideogram 4.6 Layerize splits a flat image into a rebuilt background plus separate transparent layers. Stack the outputs in order to rebuild the original picture.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | image URL, required | — | Image to split. JPEG, PNG or WebP, up to 50 MB. |
| `prompt` | string | — | What to separate into layers, up to 2,048 characters. Leave empty to let the model choose. |
| `resolution` | `auto` / `1K` / `2K` | `auto` | Resolution tier of the layers. Does not change the price. |

### Output

`outputs` is a list of PNG URLs in drawing order. The first item is the background; each later layer is transparent outside its object and is drawn on top of the previous ones.

### Billing

$0.94 per run, regardless of how many layers are returned (up to 30 foreground layers). Failed runs are not charged.

### Also on SandBase
Related: [`ideogram/4.6`](../4.6.md), [`ideogram/4.6/edit`](edit.md).

---
Machine-readable: [`catalog/models/ideogram/4.6/layerize.json`](../../../../catalog/models/ideogram/4.6/layerize.json) · Store page: https://www.sandbase.ai/model/ideogram/4.6/layerize
