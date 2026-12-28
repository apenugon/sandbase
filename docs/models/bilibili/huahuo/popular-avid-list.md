# Bilibili Huahuo Video Rankings API: pricing, parameters and code examples

`bilibili/huahuo/popular-avid-list` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fpopular-avid-list#inspect)

**Price:** $0.006 per call · **Modes:** sync

Get Huahuo commercial video rankings and engagement metrics filtered by industry category.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fpopular-avid-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fpopular-avid-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/popular-avid-list"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/popular-avid-list', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/popular-avid-list", {});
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
	result, err := c.Run(ctx, "bilibili/huahuo/popular-avid-list", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/popular-avid-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | integer |  | Page.  |
| `category` | string |  | Category.  |

## Details

This endpoint returns Huahuo video leaderboard data, including playback metrics, interaction rates, creator details, and commercial cooperation options. It allows filtering rankings by specific industry categories or retrieving overall platform performance. Requests accept an optional category filter and a page number.

### Use cases

- Analyze top-performing commercial videos across distinct industry sectors.
- Evaluate engagement metrics and interaction rates for trending promotional content.
- Review creator collaboration tiers and cooperation rates for brand planning.
- Benchmark video reach and view counts against platform leaders.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/popular-avid-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Category. |
| `page` | integer | No | Page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "avid": 117369712153855,
      "bv_id": "BV18Bam6eEBd",
      "category_names": [
        "数码家电"
      ],
      "comment_cnt": 22312,
      "cover": "http://i0.hdslb.com/bfs/archive/e623ffd79089b48ea38df81d1f4e56e1a2d7904f.jpg",
      "danmu_cnt": 55265,
      "duration": 670,
      "face": "https://i2.hdslb.com/bfs/face/40977967e89df40ae98b816895038f4f8fe1d5fb.jpg",
      "fans_num": 626152,
      "highlights_vos": [
        {
          "type": "is_history_hot",
          "value": 1
        }
      ],
      "interact_cnt": 970191,
      "interact_rate": 3.23,
      "is_collected": 0,
      "like_cnt": 640568,
      "log_date": "2026年12月26日",
      "mapping_id": 116919,
      "mcn_id": 207450595,
      "nickname": "红蓝守护者",
      "play_cnt": 30029006,
      "price_infos": [
        {
          "cooperation_type": 2,
          "cooperation_type_desc": "定制视频",
          "creative_skill": [],
          "custom_creative_skill": "",
          "custom_include_content": "",
          "custom_right_desc": "",
          "discount_price": 12500.0,
          "discount_rate": 1.0,
          "huahuo_plus_cur_price": 625.0,
          "huahuo_plus_original_price": 625.0,
          "include_content": [],
          "is_selected": 0,
          "platform_price": 12500.0,
          "price_control_status": 1,
          "price_right": []
        }
      ],
      "pub_time": 1790938800,
      "state_types": [
        4
      ],
      "title": "4名枪匪闯入豪宅，中国男子4秒13枪疯狂反击！",
      "upper_mid": 253468853,
      "upper_type": 3,
      "vt": 0
    }
  ],
  "page": 1,
  "total": 200
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].avid` | Numeric archive identifier for the video. |
| `data[].bv_id` | Unique BV string identifier for the video. |
| `data[].title` | Title of the ranked video. |
| `data[].nickname` | Display name of the video creator. |
| `data[].play_cnt` | Total view count accumulated by the video. |
| `data[].interact_cnt` | Total engagement count including likes, comments, and interactions. |
| `data[].price_infos[].cooperation_type_desc` | Description of the commercial cooperation format, such as custom or integrated video. |
| `data[].price_infos[].platform_price` | Standard platform rate listed for the cooperation format. |
| `page` | Current page number in the paginated list. |
| `total` | Total count of ranked videos available for the selected category. |

### Notes

- Set the category parameter to an empty string to view rankings across all industries.
- The page parameter uses one-based indexing.
- Each entry includes available commercial cooperation tiers and rate configurations for the creator.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/popular-avid-list.json`](../../../../catalog/models/bilibili/huahuo/popular-avid-list.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/popular-avid-list
