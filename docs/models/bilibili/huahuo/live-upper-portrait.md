# Bilibili Live Creator Profile API: pricing, parameters and code examples

`bilibili/huahuo/live-upper-portrait` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Flive-upper-portrait#inspect)

**Price:** $0.006 per call · **Modes:** sync

Retrieve live-streaming performance metrics, audience demographics, and commercial collaboration details for a Bilibili creator using organization and user identifiers.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Flive-upper-portrait#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Flive-upper-portrait#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/live-upper-portrait", "mcn_id": 207450595}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/live-upper-portrait', {'mcn_id': 207450595})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/live-upper-portrait", {
  "mcn_id": 207450595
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
	result, err := c.Run(ctx, "bilibili/huahuo/live-upper-portrait", sandbase.Params{
		"mcn_id": 207450595,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/live-upper-portrait` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mcn_id` | integer | yes | Mcn id.  |
| `upper_mid` | integer |  | Upper mid.  |

## Details

This endpoint returns live-streaming data for a creator, including audience demographics, 30-day broadcast statistics, and commercial cooperation rates. Requests require an MCN organization ID and accept an optional creator user ID to select a specific profile.

### Use cases

- Evaluate creator audience age and gender distributions before booking live broadcast endorsements.
- Check historical 30-day live stream performance including average watch counts and broadcast duration.
- Inspect cooperation rates across video placement and dynamic post formats.
- Verify agency affiliation status and commercial contact details for a live streamer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/live-upper-portrait" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mcn_id": 207450595, "upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mcn_id` | integer | Yes | Mcn id. |
| `upper_mid` | integer | No | Upper mid. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "active_status": 1,
  "anchor_content": "",
  "anchor_status": 0,
  "cover": "https://i0.hdslb.com/bfs/live/cover_edit/ab2f5bc0307f505be4380d956134ef659c3b13fb.jpg",
  "fans_metal": 45,
  "fans_num": 1128049,
  "gender": 0,
  "guard_num": 0,
  "head_img": "https://i0.hdslb.com/bfs/face/f42f8da945b08e70351a03b26f409c048135ad93.jpg",
  "honors": [],
  "is_collected": 0,
  "level": 10,
  "live_home": {
    "fans_portrait": {
      "age": [
        {
          "name": "30岁以上",
          "percent": 8.12
        }
      ],
      "city_level": [
        {
          "name": "五线",
          "percent": 8.18
        }
      ],
      "data_date": null,
      "device": [
        {
          "name": "vivo",
          "percent": 19.39
        }
      ],
      "gender": [
        {
          "name": "女",
          "percent": 28.71
        }
      ],
      "province": [
        {
          "name": "广东",
          "percent": 8.94
        }
      ],
      "status": "ready"
    },
    "overview": {
      "acu_level": null,
      "avg_danmu_cnt_30d": 0,
      "avg_live_duration_hours_30d": 0.0,
      "avg_popularity_30d": 0.0,
      "avg_watch_cnt_30d": 0,
      "data_date": "2026-12-25",
      "pcu_level": null,
      "status": "ready",
      "valid_live_days_30d": 0
    },
    "performance": {
      "area_distribution": [],
      "data_date": "2026-12-25",
      "status": "empty",
      "subarea_distribution": []
    },
    "profile": {
      "abilities": [],
      "contact_enabled": true,
      "content_square_available": false,
      "cooperation_modes": [],
      "guild_id": null,
      "guild_name": null,
      "guild_uid": null,
      "introduction": "荒诞是剑，刺破虚无！\n荒诞万岁",
      "is_signed_mcn": false,
      "live_categories": [],
      "live_square_only": false,
      "prohibit_take_order": false,
      "qq": null,
      "top_star_level": null,
      "upper_base_status": 1,
      "wechat_no": "19236428643"
    }
  },
  "mapping_id": 305817,
  "max_online": 0,
  "mcn_id": 207450595,
  "nickname": "大乾乾是顾乾宇",
  "official": {
    "desc": "",
    "role": 0,
    "title": "",
    "type": -1
  },
  "price_list": [
    {
      "cooperation_type": 1,
      "cooperation_type_desc": "植入视频",
      "creative_skill": [],
      "custom_creative_skill": "",
      "custom_include_content": "",
      "custom_right_desc": "",
      "discount_price": 50000.0,
      "discount_rate": 1.0,
      "huahuo_plus_cur_price": 2500.0,
      "huahuo_plus_original_price": 2500.0,
      "include_content": [],
      "mapping_id": 305817,
      "platform_price": 50000.0,
      "price_control_status": 1,
      "price_id": 2366170,
      "price_right": []
    }
  ],
  "region": "北京",
  "room_id": 1943247796,
  "room_status": 0,
  "room_url": "https://live.bilibili.com/1943247796",
  "score_brand": 0.0,
  "score_eco": 0.0,
  "score_hardwork": 0.0,
  "score_revenue": 0.0,
  "score_traffic": 0.0,
  "second_region": "北京",
  "state_types": [
    4
  ],
  "tag_info": null,
  "title": "乾乾b站开直播了！？别这么说！！！",
  "top3_area": [],
  "total_fans_cnt": 0,
  "upper_mid": 359844033,
  "upper_type": 3,
  "upper_type_desc": "个人UP主"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `nickname` | Display name of the creator account. |
| `fans_num` | Total follower count of the creator. |
| `room_id` | Unique room identifier for the creator's live stream. |
| `live_home.fans_portrait.age[]` | Audience demographic breakdown categorized by age groups and percentage shares. |
| `live_home.overview.avg_watch_cnt_30d` | Average viewer count per live stream session over the past 30 days. |
| `live_home.profile.introduction` | Personal biography displayed on the creator's live-streaming homepage. |
| `price_list[].cooperation_type_desc` | Description of the advertising cooperation format, such as embedded video or custom video. |
| `price_list[].platform_price` | Base rate listed on the platform for the specified cooperation format. |

### Notes

- The mcn_id parameter is required and must be provided as an integer.
- The upper_mid parameter is optional and restricts results to a specific creator under the MCN.
- Fields inside live_home.overview report zeros if the creator had no live broadcast activity within the last 30 days.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/live-upper-portrait.json`](../../../../catalog/models/bilibili/huahuo/live-upper-portrait.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/live-upper-portrait
