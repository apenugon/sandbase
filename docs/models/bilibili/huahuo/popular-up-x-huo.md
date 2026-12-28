# Bilibili X-Huo Creator Rankings API: pricing, parameters and code examples

`bilibili/huahuo/popular-up-x-huo` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fpopular-up-x-huo#inspect)

**Price:** $0.006 per call · **Modes:** sync

Retrieve Bilibili X-Huo creator rankings and commercial performance metrics by industry ID and evaluation period.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fpopular-up-x-huo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fpopular-up-x-huo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/popular-up-x-huo", "x_huo_industry_id": 1}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/popular-up-x-huo', {'x_huo_industry_id': 1})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/popular-up-x-huo", {
  "x_huo_industry_id": 1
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
	result, err := c.Run(ctx, "bilibili/huahuo/popular-up-x-huo", sandbase.Params{
		"x_huo_industry_id": 1,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/popular-up-x-huo` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page.  |
| `rank_date` | string |  | Rank date.  |
| `rank_date_type` | integer |  | Rank date type.  |
| `x_huo_industry_id` | integer | yes | X huo industry id.  |

## Details

This endpoint returns creator rankings, audience metrics, content tags, and commercial collaboration rates for Bilibili creators. It requires an industry identifier and accepts parameters for ranking interval, target period, and page number.

### Use cases

- Identify high-performing video creators within specific commercial industry sectors.
- Evaluate commercial rates and estimated CPM ranges across ranked creator profiles.
- Benchmark creator follower counts and content category tags across top accounts.
- Track monthly or quarterly ranking shifts across industry categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/popular-up-x-huo" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"x_huo_industry_id": 1}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `x_huo_industry_id` | integer | Yes | X huo industry id. |
| `rank_date_type` | integer | No | Rank date type. |
| `rank_date` | string | No | Rank date. |
| `page` | integer | No | Page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "cpm_median": "10-50",
      "face": "https://i2.hdslb.com/bfs/face/f917e85ab03124c6bb4381ecb3be0e6e01b0306e.jpg",
      "fans_num": 75582,
      "gender": 0,
      "is_collected": 0,
      "is_mcn_upper": 0,
      "log_date": null,
      "mapping_id": 128806,
      "mcn_id": 207450595,
      "nickname": "鱼羊阿",
      "partition_name": "科技",
      "pay_cost_median": "50-100",
      "price_infos": [
        {
          "cooperation_type": 2,
          "cooperation_type_desc": "定制视频",
          "creative_skill": [],
          "custom_creative_skill": "",
          "custom_include_content": "",
          "custom_right_desc": "",
          "discount_price": 6000.0,
          "discount_rate": 1.0,
          "huahuo_plus_cur_price": 300.0,
          "huahuo_plus_original_price": 300.0,
          "include_content": [],
          "is_selected": 0,
          "platform_price": 6000.0,
          "price_control_status": 1,
          "price_right": [
            "show_in_video_first_1p3"
          ]
        }
      ],
      "ranking": 1,
      "ratio": 98.4,
      "representative_cover": "http://i2.hdslb.com/bfs/archive/e2c54fb199d35e94b001bc0c00677dc977e4a526.jpg",
      "state_types": [
        4
      ],
      "tags": [
        "游戏攻略"
      ],
      "upper_mid": 328419674,
      "upper_type": 3
    }
  ],
  "page": 1,
  "total": 50
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].ranking` | Numerical rank position within the selected industry and period. |
| `data[].upper_mid` | Unique numerical identifier for the Bilibili creator account. |
| `data[].nickname` | Display username of the creator. |
| `data[].fans_num` | Total number of followers subscribed to the creator. |
| `data[].partition_name` | Primary content category or channel assigned to the creator. |
| `data[].cpm_median` | Median cost-per-mille range for advertising placements. |
| `data[].ratio` | Influence or industry relevance score. |
| `data[].tags` | List of content topic tags associated with the creator. |
| `data[].price_infos[].platform_price` | Listed base platform rate for a specific cooperation format. |
| `total` | Total number of creator records matching the query criteria across all pages. |

### Notes

- The x_huo_industry_id parameter is required; select second-level industry IDs when available.
- Set rank_date_type to 1 for monthly rankings or 2 for quarterly rankings.
- Pass rank_date in YYYY-MM format, or omit it to default to the latest completed period.
- Use page for 1-based pagination through the result set.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/popular-up-x-huo.json`](../../../../catalog/models/bilibili/huahuo/popular-up-x-huo.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/popular-up-x-huo
