# Vidu 2.0 Template to Video API: pricing, parameters and code examples

`vidu/2.0/template-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/vidu.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vidu%2F2.0%2Ftemplate-to-video#inspect)

**Price:** $0.3 per run in this example (actual price may vary) · **Modes:** async

Vidu 2.0 template-to-video turns one or more photos into a short clip using one of 181 effect templates such as hug, kiss or dreamy wedding.

## Pricing

- Depends on parameters (`params.template`).

| parameters | USD |
|---|---|
| template="dreamy_wedding" | 0.3 |
| template="romantic_lift" | 0.3 |
| template="sweet_proposal" | 0.3 |
| template="couple_arrival" | 0.3 |
| template="cupid_arrow" | 0.3 |
| template="pet_lovers" | 0.3 |

Formula: `(params.template ?? "hug") == "live_photo" ? 0.50 : (params.template ?? "hug") in ["hug", "kiss", "love_pose"] ? 0.20 : 0.30`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vidu%2F2.0%2Ftemplate-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vidu%2F2.0%2Ftemplate-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/2.0/template-to-video", "input_image_urls": ["https://static.sandbase.ai/examples/shengshu/vidu/2.0/template-to-video/input_input_image_urls_0.PNG"]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/2.0/template-to-video', {'input_image_urls': ['https://static.sandbase.ai/examples/shengshu/vidu/2.0/template-to-video/input_input_image_urls_0.PNG']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vidu/2.0/template-to-video", {
  "input_image_urls": [
    "https://static.sandbase.ai/examples/shengshu/vidu/2.0/template-to-video/input_input_image_urls_0.PNG"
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
	result, err := c.Run(ctx, "vidu/2.0/template-to-video", sandbase.Params{
		"input_image_urls": []any{"https://static.sandbase.ai/examples/shengshu/vidu/2.0/template-to-video/input_input_image_urls_0.PNG"},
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
| `seed` | integer |  | Random seed for generation  |
| `template` | string |  | AI video template to use. Pricing varies by template: Standard templates (hug, kiss, love_pose, etc.) cost 4 credits ($0.20), Premium templates (lunar_newyear, dynasty_dress, dreamy_wedding, etc.) cost 6 credits… one of: `dreamy_wedding`, `romantic_lift`, `sweet_proposal`, `couple_arrival`, `cupid_arrow`, `pet_lovers`, `lunar_newyear`, `hug`, `kiss`, `dynasty_dress`, `wish_sender`, `love_pose` …; default `"hug"` |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `9:16`; default `"16:9"` |
| `input_image_urls` | array | yes | URLs of the images to use with the template. Number of images required varies by template: 'dynasty_dress' and 'shop_frame' accept 1-2 images, 'wish_sender' requires exactly 3 images, all other templates accept only 1…  |

## Details

Vidu 2.0 template-to-video turns one or more photos into a short clip using one of 181 effect templates such as hug, kiss or dreamy wedding.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `aspect_ratio` | `16:9` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `template` | string, 181 options | `hug` | Effect template. Most cost $0.30; `hug`, `kiss`, `love_pose` $0.20; `live_photo` $0.50. |
| `input_image_urls` | array, required | — | Photo URLs used by the template (some templates take two people). |
### Billing
You pay per clip, by template tier:
| Template | Price |
|---|---|
| `hug`, `kiss`, `love_pose` | $0.20 |
| other templates | $0.30 |
| `live_photo` | $0.50 |
Failed runs are not charged.
### Prompting
- Use clear, front-facing photos; the template drives the motion.
### Also on SandBase
Related: [`vidu/2.0/image-to-video`](image-to-video.md), [`vidu/2.0/reference-to-image`](reference-to-image.md), [`vidu/2.0/reference-to-video`](reference-to-video.md), [`vidu/q4/image-to-video`](../q4/image-to-video.md), [`vidu/q3/text-to-video`](../q3/text-to-video.md).

---
Machine-readable: [`catalog/models/vidu/2.0/template-to-video.json`](../../../../catalog/models/vidu/2.0/template-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/2.0/template-to-video
