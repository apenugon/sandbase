# Vidu Q1 Reference to Video API: pricing, parameters and code examples

`vidu/q1/reference-to-video` · video generation model · Vidu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/vidu.md) · [Browse by type](../../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vidu%2Fq1%2Freference-to-video#inspect)

**Price:** $0.4 per run · **Modes:** async

Vidu Q1 reference-to-video generates a 5 second clip that keeps the subjects of up to 7 reference images, with optional background music.

## Pricing

- **$0.4 per run** (USD)
- Formula: `0.40`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vidu%2Fq1%2Freference-to-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vidu%2Fq1%2Freference-to-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vidu/q1/reference-to-video", "prompt": "A young woman and a monkey inside a colorful house", "reference_image_urls": ["https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_0.png", "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_1.png", "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_2.png"]}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vidu/q1/reference-to-video', {'prompt': 'A young woman and a monkey inside a colorful house', 'reference_image_urls': ['https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_0.png', 'https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_1.png', 'https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_2.png']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vidu/q1/reference-to-video", {
  "prompt": "A young woman and a monkey inside a colorful house",
  "reference_image_urls": [
    "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_0.png",
    "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_1.png",
    "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_2.png"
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
	result, err := c.Run(ctx, "vidu/q1/reference-to-video", sandbase.Params{
		"prompt": "A young woman and a monkey inside a colorful house",
		"reference_image_urls": []any{"https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_0.png", "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_1.png", "https://static.sandbase.ai/examples/shengshu/vidu/q1/reference-to-video/input_reference_image_urls_2.png"},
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
| `bgm` | boolean |  | Whether to add background music to the generated video default `false` |
| `seed` | integer |  | Random seed for generation  |
| `prompt` | string | yes | Text prompt for video generation, max 1500 characters  |
| `aspect_ratio` | string |  | The aspect ratio of the generated image. one of: `16:9`, `1:1`, `9:16`; default `"16:9"` |
| `movement_amplitude` | string |  | The movement amplitude of objects in the frame one of: `auto`, `small`, `medium`, `large`; default `"auto"` |
| `reference_image_urls` | array | yes | URLs of the reference images to use for consistent subject appearance. Q1 model supports up to 7 reference images.  |

## Details

Vidu Q1 reference-to-video generates a 5 second clip that keeps the subjects of up to 7 reference images, with optional background music.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Text instruction. |
| `aspect_ratio` | `16:9` / `1:1` / `9:16` | `16:9` | Output frame shape. |
| `seed` | integer | random | Fix it to compare prompt changes. |
| `bgm` | boolean | false | Add background music. |
| `movement_amplitude` | `auto` / `small` / `medium` / `large` | `auto` | How much the subject and camera move. |
| `reference_image_urls` | array, required | — | Reference image URLs; the subjects are kept in the output (up to 7; 4 when videos are given). |
### Billing
You pay a flat price per clip:
| Output | Price |
|---|---|
| 1 clip | $0.40 |
Failed runs are not charged.
### Prompting
- Use clean reference images of each subject and describe how they interact.
### Also on SandBase
Related: [`vidu/q1/image-to-video`](image-to-video.md), [`vidu/q1/start-end-to-video`](start-end-to-video.md), [`vidu/q1/text-to-video`](text-to-video.md), [`vidu/q4/image-to-video`](../q4/image-to-video.md), [`vidu/q3/text-to-video`](../q3/text-to-video.md).

---
Machine-readable: [`catalog/models/vidu/q1/reference-to-video.json`](../../../../catalog/models/vidu/q1/reference-to-video.json) · Store page: https://www.sandbase.ai/model/vidu/q1/reference-to-video
