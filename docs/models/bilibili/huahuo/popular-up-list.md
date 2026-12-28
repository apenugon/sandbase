# Bilibili Creator Rankings API: pricing, parameters and code examples

`bilibili/huahuo/popular-up-list` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fpopular-up-list#inspect)

**Price:** $0.006 per call · **Modes:** sync

List ranked Bilibili creators filtered by ranking tier and content category.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fpopular-up-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fpopular-up-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/popular-up-list"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/popular-up-list', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/popular-up-list", {});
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
	result, err := c.Run(ctx, "bilibili/huahuo/popular-up-list", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/popular-up-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page.  |
| `tid_name` | string |  | Tid name.  |
| `rank_cate` | integer |  | Rank cate.  |

## Details

Retrieve leaderboard standings for Bilibili creators categorized by breakout growth, high engagement value, or top-tier performance. Requests accept a ranking category code, an optional content vertical filter, and a page index. Responses provide account metrics such as follower counts, interaction rates, median views, and commercial cooperation details.

### Use cases

- Identify fast-growing breakout influencers on Bilibili for brand outreach campaigns.
- Benchmark creator engagement and median view performance within specific content categories.
- Track follower growth rates and top-tier creator standings across the platform.
- Inspect commercial sponsorship quote ranges and ad formats offered by target creators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/popular-up-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `rank_cate` | integer | No | Rank cate. |
| `tid_name` | string | No | Tid name. |
| `page` | integer | No | Page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "avg_interact_rate": 12.25,
      "avg_play": 4015380,
      "face": "https://i0.hdslb.com/bfs/face/f42f8da945b08e70351a03b26f409c048135ad93.jpg",
      "fans_inc": 44488,
      "fans_inc_rate": 4.13,
      "fans_num": 1128049,
      "gender": 0,
      "is_collected": 0,
      "is_mcn_upper": 0,
      "is_treasure_up": 0,
      "log_date": "2026年12月21日",
      "mapping_id": 305817,
      "mcn_id": 207450595,
      "median_interact_rate": 11.21,
      "median_play": 3368874,
      "median_play_vt": 0,
      "nickname": "大乾乾是顾乾宇",
      "price_infos": [
        {
          "cooperation_type": 2,
          "cooperation_type_desc": "定制视频",
          "creative_skill": [],
          "custom_creative_skill": "",
          "custom_include_content": "",
          "custom_right_desc": "",
          "discount_price": 90000.0,
          "discount_rate": 1.0,
          "huahuo_plus_cur_price": 4500.0,
          "huahuo_plus_original_price": 4500.0,
          "include_content": [],
          "is_selected": 0,
          "platform_price": 90000.0,
          "price_control_status": 1,
          "price_right": []
        }
      ],
      "ranking": 1,
      "ratio": "97.73",
      "representative_cover": "http://i1.hdslb.com/bfs/archive/2c89ac82e8856cd2649669e41106db4a9a61d8b8.jpg",
      "representive_cover": "http://i1.hdslb.com/bfs/archive/2c89ac82e8856cd2649669e41106db4a9a61d8b8.jpg",
      "state_types": [
        4
      ],
      "tags": [
        "生活Vlog"
      ],
      "upper_mid": 359844033,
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
| `data[].ranking` | Rank position of the creator on the selected leaderboard. |
| `data[].nickname` | Display name of the Bilibili creator. |
| `data[].upper_mid` | Unique account ID of the Bilibili creator. |
| `data[].fans_num` | Total follower count for the creator. |
| `data[].fans_inc` | Net follower count gained over the tracking period. |
| `data[].avg_play` | Average video view count across tracked uploads. |
| `data[].avg_interact_rate` | Average interaction percentage across tracked uploads. |
| `data[].median_play` | Median video view count. |
| `data[].price_infos[].platform_price` | Platform reference fee for the specific cooperation format. |
| `total` | Total number of creator entries available in the ranking query. |

### Notes

- Set `rank_cate` to 1 for breakout creators, 2 for high-value creators, or 3 for top-tier creators.
- An empty string in `tid_name` queries across all content categories.
- Results are paginated using the 1-based `page` parameter.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/popular-up-list.json`](../../../../catalog/models/bilibili/huahuo/popular-up-list.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/popular-up-list
