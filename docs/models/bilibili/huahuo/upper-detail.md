# Bilibili Creator Profile and Analytics API: pricing, parameters and code examples

`bilibili/huahuo/upper-detail` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-detail#inspect)

**Price:** $0.006 per call · **Modes:** sync

Retrieve commercial metrics, audience demographics, and collaboration rates for a Bilibili creator using their member ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-detail", "upper_mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-detail', {'upper_mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-detail", {
  "upper_mid": 359844033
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-detail", sandbase.Params{
		"upper_mid": 359844033,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upper_mid` | integer | yes | Upper mid.  |

## Details

This endpoint delivers profile analytics and commercial data for a specified Bilibili creator. It returns audience demographics, interaction performance, top video highlights, and standard collaboration quotes. Requests require the creator's member ID (upper_mid).

### Use cases

- Evaluate creator audience demographics such as age, gender, and geographic distribution before planning advertising campaigns.
- Benchmark creator performance metrics like median view counts and interaction ratios against category averages.
- Inspect commercial partnership tiers and rates for customized video or product placement integrations.
- Identify creator content categories and video duration distributions to verify alignment with brand requirements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "active_status": 1,
  "age_distributions": [
    {
      "count": 46.9,
      "section_desc": "0~17岁"
    }
  ],
  "age_distributions_audience": [
    {
      "count": 27.03,
      "section_desc": "0~17岁"
    }
  ],
  "app_vv_percent": 0.7918,
  "attention_user_distributed_tags": [],
  "attention_user_feature_tags": null,
  "average_barrage_cnt": 4239,
  "average_barrage_cnt_other_h": 1113,
  "average_barrage_cnt_other_l": null,
  "average_collect_cnt": 37163,
  "average_collect_cnt_other_h": 6765,
  "average_collect_cnt_other_l": null,
  "average_comment_cnt": 3617,
  "average_comment_cnt_other_h": 882,
  "average_comment_cnt_other_l": null,
  "average_interactive_rate": 0.1143,
  "average_interactive_rate_other_h": 0.0857,
  "average_interactive_rate_other_l": null,
  "average_like_cnt": 324864,
  "average_like_cnt_other_h": 33784,
  "average_like_cnt_other_l": null,
  "average_play_cnt": 3442870,
  "average_play_cnt_other_h": 779151,
  "average_play_cnt_other_l": null,
  "award_type_2023": 0,
  "category_names": [
    "游戏"
  ],
  "character_tag": [],
  "city_distributions": [
    {
      "count": 11.82,
      "section_desc": "一线"
    }
  ],
  "custom_video_pricing_set": 0,
  "device_distributions": [
    {
      "count": 19.39,
      "section_desc": "vivo"
    }
  ],
  "device_distributions_audience": [
    {
      "count": 21.1,
      "section_desc": "小米"
    }
  ],
  "dyn_median_interact_num": 251847,
  "dyn_median_view_num": 136610,
  "fans_like_num": 13076716,
  "fans_num": 1128049,
  "fans_vv_distributions_audience": [
    {
      "count": 20.27,
      "section_desc": "粉丝"
    }
  ],
  "first_categories_profile": [
    "游戏"
  ],
  "first_categories_profile_audience": [
    "游戏"
  ],
  "gender_desc": "男",
  "has_view_live_broadcast_auth": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `upper_mid` | The unique numerical identifier of the Bilibili creator. |
| `nickname` | The display name of the creator. |
| `fans_num` | The total count of followers subscribed to the creator account. |
| `overview_v3.brand.median_play_30d_cnt` | The median video view count over the previous 30 days. |
| `overview_v3.brand.median_interact_rate` | The median engagement rate calculated across recent video releases. |
| `age_distributions[].section_desc` | The label identifying the age bracket for follower demographic breakdowns. |
| `upper_prices[].cooperation_type_desc` | The text description of the collaboration type, such as customized or embedded video. |
| `upper_prices[].platform_price` | The quoted commercial rate for the specified collaboration format. |
| `top_draft_info.top_interact_draft.bvid` | The unique video identifier for the creator's highest-interacting video. |

### Notes

- Requires a valid numerical creator account ID passed in upper_mid.
- Demographic breakdown fields differentiate between subscribed followers (*_distributions) and general viewers (*_distributions_audience).
- Inactive metrics or unconfigured collaboration tiers return empty arrays or null values.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-detail.json`](../../../../catalog/models/bilibili/huahuo/upper-detail.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-detail
