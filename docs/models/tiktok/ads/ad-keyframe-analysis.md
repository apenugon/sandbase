# TikTok Ad Keyframe Analysis API: pricing, parameters and code examples

`tiktok/ads/ad-keyframe-analysis` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fads%2Fad-keyframe-analysis#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns keyframe performance metrics across video ad timestamps for a specified material ID, including retention and conversion figures.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fads%2Fad-keyframe-analysis#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fads%2Fad-keyframe-analysis#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/ads/ad-keyframe-analysis", "material_id": "7164467399885864962"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/ads/ad-keyframe-analysis', {'material_id': '7164467399885864962'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/ads/ad-keyframe-analysis", {
  "material_id": "7164467399885864962"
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
	result, err := c.Run(ctx, "tiktok/ads/ad-keyframe-analysis", sandbase.Params{
		"material_id": "7164467399885864962",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/ads/ad-keyframe-analysis` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `metric` | string |  | Analysis metric (retain_ctr, retain_cvr, click_cnt, convert_cnt, play_retain_cnt)  |
| `material_id` | string | yes | Ad material ID, required parameter  |

## Details

Fetch frame-by-frame audience engagement and drop-off metrics for an ad video using its `material_id`.

### Use cases

- Identify exact video timestamps where audience drop-off occurs.
- Compare retention and conversion rates across creative keyframes.
- Optimize ad pacing and hook placement based on frame-level metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/ads/ad-keyframe-analysis" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"material_id": "<material_id>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `material_id` | string | Yes | Ad material ID, required parameter |
| `metric` | string | No | Analysis metric (retain_ctr, retain_cvr, click_cnt, convert_cnt, play_retain_cnt) |

### Notes

- Supported `metric` values include retain_ctr, retain_cvr, click_cnt, convert_cnt, and play_retain_cnt.
- Requires a valid `material_id` representing the ad creative.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [TikTok Ad Interactive Analysis](/apis/tiktok/ads/ad-interactive-analysis): Returns audience retention and interaction analytics across video timestamps for a specified ad creative.
- [TikTok Ad Material Percentile Rankings](/apis/tiktok/ads/ad-percentile): Returns ad performance percentile rankings within the industry for a specific ad material.
- [TikTok Ad Detail](/apis/tiktok/ads/ads-detail): Returns detailed information about a single TikTok ad, including creative content, creator information, and engagement performance metrics using a specific ad …

---
Machine-readable: [`catalog/models/tiktok/ads/ad-keyframe-analysis.json`](../../../../catalog/models/tiktok/ads/ad-keyframe-analysis.json) · Store page: https://www.sandbase.ai/model/tiktok/ads/ad-keyframe-analysis
