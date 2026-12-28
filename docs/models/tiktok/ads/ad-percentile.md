# TikTok Ad Material Percentile Rankings API: pricing, parameters and code examples

`tiktok/ads/ad-percentile` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fads%2Fad-percentile#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns ad performance percentile rankings within the industry for a specific ad material. Supports filtering by metrics like CTR or conversion rate and time period.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fads%2Fad-percentile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fads%2Fad-percentile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<material_id>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/ads/ad-percentile", "material_id": "<material_id>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/ads/ad-percentile', {'material_id': '<material_id>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/ads/ad-percentile", {
  "material_id": "<material_id>"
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
	result, err := c.Run(ctx, "tiktok/ads/ad-percentile", sandbase.Params{
		"material_id": "<material_id>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/ads/ad-percentile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `metric` | string |  | Analysis metric (ctr_percentile, time_attr_conversion_rate_percentile, click_cnt_percentile, time_attr_convert_cnt_percentile, show_cnt_percentile)  |
| `material_id` | string | yes | Ad material ID, required parameter  |
| `period_type` | integer |  | Time period in days, default 180  |

## Details

Look up industry benchmark percentiles for ad performance using a required `material_id`. You can specify an individual `metric` and configure the evaluation window with `period_type`.

### Use cases

- Compare ad click-through rate rankings against industry benchmarks.
- Evaluate conversion rate percentiles to identify top-performing creatives.
- Analyze relative show count and click count data across custom time windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/ads/ad-percentile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"material_id": "<material_id>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `material_id` | string | Yes | Ad material ID, required parameter |
| `metric` | string | No | Analysis metric (ctr_percentile, time_attr_conversion_rate_percentile, click_cnt_percentile, time_attr_convert_cnt_percentile, show_cnt_percentile) |
| `period_type` | integer | No | Time period in days, default 180 |

### Notes

- `material_id` is required to identify the ad creative.
- `metric` options include `ctr_percentile`, `time_attr_conversion_rate_percentile`, `click_cnt_percentile`, `time_attr_convert_cnt_percentile`, and `show_cnt_percentile`.
- `period_type` sets the time period in days and defaults to 180.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [TikTok Ad Interactive Analysis](/apis/tiktok/ads/ad-interactive-analysis): Returns audience retention and interaction analytics across video timestamps for a specified ad creative.
- [TikTok Ad Keyframe Analysis](/apis/tiktok/ads/ad-keyframe-analysis): Returns keyframe performance metrics across video ad timestamps for a specified material ID, including retention and conversion figures.
- [TikTok Ad Detail](/apis/tiktok/ads/ads-detail): Returns detailed information about a single TikTok ad, including creative content, creator information, and engagement performance metrics using a specific ad …

---
Machine-readable: [`catalog/models/tiktok/ads/ad-percentile.json`](../../../../catalog/models/tiktok/ads/ad-percentile.json) · Store page: https://www.sandbase.ai/model/tiktok/ads/ad-percentile
