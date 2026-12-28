# Tripo Edit Multiview API: pricing, parameters and code examples

`tripo3d/tripo/edit-multiview` · image generation model · Tripo3D · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tripo3d.md) · [Browse by type](../../../../docs/INDEX.md#image) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tripo3d%2Ftripo%2Fedit-multiview#inspect)

**Price:** $0.2 per run in this example (actual price may vary) · **Modes:** async

Tripo Edit Multiview generates front, left, back and right views from one image and applies text edits to chosen views, keeping the views consistent.

## Pricing

- Depends on parameters (`params.prompts`).

| parameters | USD |
|---|---|
| defaults | 0.2 |

Formula: `0.10 + 0.05 * len(params.prompts ?? [])`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fedit-multiview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tripo3d%2Ftripo%2Fedit-multiview#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripo3d/tripo/edit-multiview", "image": "https://static.sandbase.ai/examples/1b1ef445-233f-489b-a7bf-5387efc18004/input/e376eac6-762c-4781-a154-8ef6acea5057.jpg", "prompts": [{"prompt": "turn the rings into glittering ice crystals", "view": "front"}, {"prompt": "add a small grey cratered moon orbiting on a thin wire", "view": "right"}]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tripo3d/tripo/edit-multiview', {'image': 'https://static.sandbase.ai/examples/1b1ef445-233f-489b-a7bf-5387efc18004/input/e376eac6-762c-4781-a154-8ef6acea5057.jpg', 'prompts': [{'prompt': 'turn the rings into glittering ice crystals', 'view': 'front'}, {'prompt': 'add a small grey cratered moon orbiting on a thin wire', 'view': 'right'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tripo3d/tripo/edit-multiview", {
  "image": "https://static.sandbase.ai/examples/1b1ef445-233f-489b-a7bf-5387efc18004/input/e376eac6-762c-4781-a154-8ef6acea5057.jpg",
  "prompts": [
    {
      "prompt": "turn the rings into glittering ice crystals",
      "view": "front"
    },
    {
      "prompt": "add a small grey cratered moon orbiting on a thin wire",
      "view": "right"
    }
  ]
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
	result, err := c.Run(ctx, "tripo3d/tripo/edit-multiview", sandbase.Params{
		"image": "https://static.sandbase.ai/examples/1b1ef445-233f-489b-a7bf-5387efc18004/input/e376eac6-762c-4781-a154-8ef6acea5057.jpg",
		"prompts": []any{map[string]any{
			"prompt": "turn the rings into glittering ice crystals",
			"view": "front",
		}, map[string]any{
			"prompt": "add a small grey cratered moon orbiting on a thin wire",
			"view": "right",
		}},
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
| `prompts` | array | yes | 1 to 4 edits, one per view: {"view": "front\|left\|back\|right", "prompt": "..."} (prompt up to 1,024 characters).  |

## Details

Tripo Edit Multiview generates front, left, back and right views from one image and applies text edits to chosen views, keeping the views consistent.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `image` | string, required | — | Input image; the subject should stand out from a clean background. |
| `prompts` | array, required | — | 1 to 4 edits, one per view: {"view": "front|left|back|right", "prompt": "..."} (prompt up to 1,024 characters). |
### Output
- `url`: Front view (edited if requested).
- `left_view`: Left view.
- `back_view`: Back view.
- `right_view`: Right view.
### Billing
$0.10 for the four views plus $0.05 per edited view.
Failed runs are not charged.

---
Machine-readable: [`catalog/models/tripo3d/tripo/edit-multiview.json`](../../../../catalog/models/tripo3d/tripo/edit-multiview.json) · Store page: https://www.sandbase.ai/model/tripo3d/tripo/edit-multiview
