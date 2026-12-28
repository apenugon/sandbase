# Bilibili Bangumi Details API: pricing, parameters and code examples

`bilibili/web/bangumi-detail` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fbangumi-detail#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieve season metadata, episode lists, extra clips, and play statistics for an anime or bangumi release using an episode ID or season ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fbangumi-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fbangumi-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/bangumi-detail", "season_id": 28747}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/bangumi-detail', {'season_id': 28747})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/bangumi-detail", {
  "season_id": 28747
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
	result, err := c.Run(ctx, "bilibili/web/bangumi-detail", sandbase.Params{
		"season_id": 28747,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/bangumi-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ep_id` | integer |  | Episode ID; provide either ep_id or season_id  |
| `season_id` | integer |  | Season ID; provide either ep_id or season_id  |

## Details

This endpoint returns comprehensive metadata for a Bilibili bangumi season, including regular episodes, bonus media sections, cast listings, ratings, and view counts. Users supply either an episode identifier or a season identifier to fetch the full season record. Providing an episode identifier resolves and returns the complete parent season.

### Use cases

- Track aggregate view counts and episode engagement metrics for anime releases.
- Map regular episode rosters alongside preview clips and theme song extras.
- Display anime series synopses, user review scores, and voice actor credits on media aggregators.
- Resolve specific episode URLs back to their parent season details and associated broadcast schedules.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/bangumi-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"season_id": 28747}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ep_id` | integer | No | Episode ID; provide either ep_id or season_id |
| `season_id` | integer | No | Season ID; provide either ep_id or season_id |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "message": "success",
  "result": {
    "activity": {
      "head_bg_url": "",
      "id": 0,
      "title": ""
    },
    "actors": "配音导演：欧阳萱\n统筹：吴晞\n韩立：钱文青\n温天仁：故里\n金魁：王秋明\n甲辰：栾立胜\n凌玉灵：张予佟\n风希：刘思岑\n公孙云：张树斌\n妙鹤：傅晨阳\n极阴：赵铭洲\n绿袍：贺文潇\n双圣女：黎筱濛\n于修士：区卬\n今霞：凃雄飞\n易道友：温健\n星宫护法：王语\n其他配音演员：沈倩、吴晞、董灿、邢子皓、白雨松\n范掌柜：李楠",
    "alias": "",
    "areas": [
      {
        "id": 1,
        "name": "中国大陆"
      }
    ],
    "bkg_cover": "",
    "cover": "https://i0.hdslb.com/bfs/bangumi/image/37158f7e4287df58e7315fb6583e77f1baa51d81.jpg",
    "delivery_fragment_video": false,
    "enable_vt": false,
    "episodes": [
      {
        "aid": 478818261,
        "badge": "",
        "badge_info": {
          "bg_color": "#FB7299",
          "bg_color_night": "#D44E7D",
          "text": ""
        },
        "badge_type": 0,
        "bvid": "BV1vT411d7QE",
        "cid": 1022370693,
        "cover": "http://i0.hdslb.com/bfs/archive/5ac571880f996eead5af559de2509228e20164cf.jpg",
        "dimension": {
          "height": 1080,
          "rotate": 0,
          "width": 1920
        },
        "duration": 1203160,
        "enable_vt": false,
        "ep_id": 733316,
        "from": "bangumi",
        "id": 733316,
        "is_view_hide": false,
        "link": "https://www.bilibili.com/bangumi/play/ep733316",
        "long_title": "凡人风起天南1重制版",
        "pub_time": 1675566000,
        "pv": 0,
        "release_date": "",
        "rights": {
          "allow_dm": 1,
          "allow_download": 1,
          "area_limit": 0,
          "cache_auth": 0
        },
        "section_type": 0,
        "share_copy": "《凡人修仙传》第1话 凡人风起天南1重制版",
        "share_url": "https://www.bilibili.com/bangumi/play/ep733316",
        "short_link": "https://b23.tv/ep733316",
        "showDrmLoginDialog": false,
        "show_title": "第1话 凡人风起天南1重制版",
        "skip": {
          "ed": {
            "end": 0,
            "start": 0
          },
          "op": {
            "end": 0,
            "start": 0
          }
        },
        "status": 2,
        "subtitle": "已观看78.7亿次",
        "title": "1",
        "vid": ""
      }
    ],
    "evaluate": "看机智的凡人小子韩立如何稳健发展、步步为营，战魔道、夺至宝、驰骋星海、快意恩仇，成为纵横三界的强者。他日仙界重相逢，一声道友尽沧桑。",
    "freya": {
      "bubble_desc": "进来聊个5块钱的~",
      "bubble_show_cnt": 10000,
      "icon_show": 1
    },
    "hide_ep_vv_vt_dm": 1,
    "icon_font": {
      "name": "playdata-square-line@500",
      "text": "78.7亿"
    },
    "jp_title": "",
    "link": "http://www.bilibili.com/bangumi/media/md28223043/",
    "media_id": 28223043,
    "mode": 2,
    "new_ep": {
      "desc": "6月13日起 每周六11:00",
      "id": 3854830,
      "is_new": 1,
      "title": "206"
    },
    "payment": {
      "discount": 100,
      "pay_type": {
        "allow_discount": 0,
        "allow_pack": 0,
        "allow_ticket": 0,
        "allow_time_limit": 0,
        "allow_vip_discount": 0,
        "forbid_bb": 0
      },
      "price": "0.0",
      "promotion": "",
      "tip": "大会员专享观看特权哦~",
      "view_start_time": 0,
      "vip_discount": 100,
      "vip_first_promotion": "",
      "vip_price": "0",
      "vip_promotion": "成为大会员抢先修仙"
    },
    "play_strategy": {
      "strategies": [
        "common_section-formal_first_ep"
      ]
    },
    "positive": {
      "id": 38618,
      "title": "正片"
    },
    "publish": {
      "is_finish": 0,
      "is_started": 1,
      "pub_time": "2020-07-25 20:00:00",
      "pub_time_show": "2020年07月25日20:00",
      "unknow_pub_date": 0,
      "weekday": 0
    },
    "rating": {
      "count": 504852,
      "score": 9.7
    },
    "record": "",
    "rights": {
      "allow_bp": 0,
      "allow_bp_rank": 0,
      "allow_download": 1,
      "allow_review": 1,
      "area_limit": 1846,
      "ban_area_show": 1,
      "can_watch": 1,
      "copyright": "dujia",
      "forbid_pre": 0,
      "freya_white": 0,
      "is_cover_show": 0,
      "is_preview": 1,
      "is_sponsor": 0,
      "only_vip_download": 1,
      "resource": "",
      "watch_platform": 0
    },
    "season_id": 28747,
    "season_title": "凡人修仙传",
    "seasons": [
      {
        "badge": "出品",
        "badge_info": {
          "bg_color": "#00C0FF",
          "bg_color_night": "#0B91BE",
          "text": "出品"
        },
        "badge_type": 1,
        "cover": "https://i0.hdslb.com/bfs/bangumi/image/37158f7e4287df58e7315fb6583e77f1baa51d81.jpg",
        "enable_vt": false,
        "horizontal_cover_1610": "https://i0.hdslb.com/bfs/bangumi/image/51bb6aade55f2882b72e48b299f8ec7e5a06e471.jpg",
        "horizontal_cover_169": "https://i0.hdslb.com/bfs/bangumi/image/ae2cc326986139e66341f3a62a2110f9c9c251c6.png",
        "icon_font": {
          "name": "playdata-square-line@500",
          "text": "78.7亿"
        },
        "media_id": 28223043,
        "new_ep": {
          "cover": "http://i0.hdslb.com/bfs/archive/4b4631db0073119745d6caf2c9543fd6a905b90c.jpg",
          "id": 3854830,
          "index_show": "更新至第206话"
        },
        "season_id": 28747,
        "season_title": "动画",
        "season_type": 4,
        "stat": {
          "favorites": 18269709,
          "series_follow": 18269523,
          "views": 7870910344,
          "vt": 0
        }
      }
    ],
    "section": [
      {
        "attr": 0,
        "episode_id": 0,
        "episode_ids": [],
        "episodes": [
          {
            "aid": 117846252194433,
            "badge": "",
            "badge_info": {
              "bg_color": "#FB7299",
              "bg_color_night": "#D44E7D",
              "text": ""
            },
            "badge_type": 0,
            "bvid": "BV1xbSTzgEtM",
            "cid": 44764824291,
            "cover": "http://i0.hdslb.com/bfs/archive/d2c141353db01425e3bdbce8d1d4efa544e24783.jpg",
            "dimension": {
              "height": 1080,
              "rotate": 0,
              "width": 1920
            },
            "duration": 49000,
            "enable_vt": false,
            "ep_id": 9433964,
            "from": "bangumi",
            "icon_font": {
              "name": "playdata-square-line@500",
              "text": "6万"
            },
            "id": 9433964,
            "is_view_hide": false,
            "link": "https://www.bilibili.com/bangumi/play/ep9433964",
            "long_title": "边界大战拉开帷幕",
            "pub_time": 1798340400,
            "pv": 0,
            "release_date": "",
            "rights": {
              "allow_dm": 1,
              "allow_download": 1,
              "area_limit": 0,
              "cache_auth": 0
            },
            "section_type": 2,
            "share_copy": "《凡人修仙传》导视PV 边界大战拉开帷幕",
            "share_url": "https://www.bilibili.com/bangumi/play/ep9433964",
            "short_link": "https://b23.tv/ep9433964",
            "showDrmLoginDialog": false,
            "show_title": "导视PV 边界大战拉开帷幕",
            "skip": {
              "ed": {
                "end": 0,
                "start": 0
              },
              "op": {
                "end": 0,
                "start": 0
              }
            },
            "stat": {
              "coin": 1736,
              "danmakus": 65,
              "likes": 4392,
              "play": 60234,
              "reply": 395,
              "vt": 0
            },
            "stat_for_unity": {
              "coin": 1736,
              "danmaku": {
                "icon": "danmu-square-line@500",
                "pure_text": "",
                "text": "65",
                "value": 65
              },
              "likes": 4392,
              "reply": 395,
              "vt": {
                "icon": "playdata-square-line@500",
                "pure_text": "6万播放",
                "text": "6万",
                "value": 60234
              }
            },
            "status": 2,
            "subtitle": "已观看78.7亿次",
            "title": "导视PV",
            "vid": ""
          }
        ],
        "id": 214158,
        "title": "特别花絮",
        "type": 2,
        "type2": 0
      }
    ],
    "series": {
      "display_type": 0,
      "series_id": 4727,
      "series_title": "凡人修仙传"
    },
    "share_copy": "《凡人修仙传》韩立奔赴慕兰之战",
    "share_sub_title": "韩立奔赴慕兰之战",
    "share_url": "https://www.bilibili.com/bangumi/play/ss28747",
    "show": {
      "wide_screen": 0
    },
    "show_season_type": 4,
    "square_cover": "https://i0.hdslb.com/bfs/bangumi/image/e498647cae38ac05efb4f1119b36e8e911b22b34.png",
    "staff": "原著：忘语\n出品人：李旎 陈旻 王裕仁\n总制片人：张圣晏 陈旻 李明远 周颉\n总监制：朱贝宁 王裕仁 赵锐\n监制：王诤\n总策划：陈卿\n制片人：娄婷、王晶呈、史宁宁、安香\n制片：张佶骏\n执行制片：顾丽娜\n执行导演：翁志力 陈佳煊\n视效总监：孙宁宁 李旻真 冉智杰\n动画总监：李震 翁志力\n人物设计总监：刘海燕\n场景设...",
    "stat": {
      "coins": 73539516,
      "danmakus": 45744500,
      "favorite": 9505220,
      "favorites": 18269709,
      "follow_text": "1826.9万追番",
      "likes": 71997493,
      "reply": 3617404,
      "share": 1549393,
      "views": 7870910344,
      "vt": 0
    },
    "status": 13,
    "styles": [
      "小说改"
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.season_id` | The unique numeric identifier for the bangumi season. |
| `result.season_title` | The primary title of the bangumi series or season. |
| `result.evaluate` | The official synopsis and summary description of the season. |
| `result.rating.score` | The average user review score for the season. |
| `result.rating.count` | The total number of user ratings submitted for the season. |
| `result.episodes[].id` | The unique numeric identifier of an individual regular episode. |
| `result.episodes[].bvid` | The Bilibili video identifier associated with the regular episode. |
| `result.episodes[].long_title` | The full descriptive title of the regular episode. |
| `result.section[].episodes[].stat.play` | The play count for an additional media clip such as a preview or theme song. |
| `result.seasons[].stat.views` | The total aggregate view count across the entire season. |

### Notes

- Provide exactly one identifier: either ep_id or season_id as a positive integer.
- Supplying both ep_id and season_id simultaneously or omitting both results in a 422 error.
- Values should be numeric IDs extracted from URLs without their 'ep' or 'ss' prefixes.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/bangumi-detail.json`](../../../../catalog/models/bilibili/web/bangumi-detail.json) · Store page: https://www.sandbase.ai/model/bilibili/web/bangumi-detail
