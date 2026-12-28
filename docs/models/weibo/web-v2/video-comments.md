# Weibo Video Comments API: pricing, parameters and code examples

`weibo/web-v2/video-comments` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/weibo.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fweb-v2%2Fvideo-comments#inspect)

**Price:** $0.001 per call · **Modes:** sync

Get top-level comments for a Weibo video post using its video object ID. Returns comment text, engagement statistics, author details, and reply counts.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fweb-v2%2Fvideo-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fweb-v2%2Fvideo-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/web-v2/video-comments", "oid": "1034:5360735161876496"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/web-v2/video-comments', {'oid': '1034:5360735161876496'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/web-v2/video-comments", {
  "oid": "1034:5360735161876496"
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
	result, err := c.Run(ctx, "weibo/web-v2/video-comments", sandbase.Params{
		"oid": "1034:5360735161876496",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/web-v2/video-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `oid` | string | yes | Full video object ID, including the 1034: prefix  |
| `count` | integer |  | Requested comment count, 1–20  |
| `max_id` | string |  | Pagination cursor  |

## Details

This endpoint retrieves top-level comments associated with a specific Weibo video post. It requires the full video object ID (`oid`) with its numeric prefix and accepts an optional count parameter. Subsequent pages are fetched by passing the cursor from the previous response.

### Use cases

- Analyze viewer feedback and engagement trends on specific video clips.
- Identify popular remarks by sorting and filtering comment like counts.
- Monitor audience reactions on sponsored or promotional video campaigns.
- Collect top-level discussions for sentiment analysis and research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/web-v2/video-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"oid": "1034:5360735161876496"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `oid` | string | Yes | Full video object ID, including the 1034: prefix |
| `count` | integer | No | Requested comment count, 1–20 |
| `max_id` | string | No | Pagination cursor |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "allow_follow": false,
      "analysis_extra": "author_uid:6035224571|mid:5360752028288096|rid:5243414985447304581",
      "biz_mark_type": 0,
      "cmt_ext": "level_type:1",
      "comments": [],
      "created_at": "Tue Nov 03 11:33:07 +0800 2026",
      "degrade_type": "normal",
      "disable_reply": 0,
      "floor_number": 66,
      "hot_icon": {
        "url": "https://h5.sinaimg.cn/upload/100/1640/2022/09/20/comments_icon_hotcomment.png",
        "wh_ratio": "1.44"
      },
      "id": 5361131371891111,
      "idstr": "5361131371891111",
      "isExpand": false,
      "isLikedByMblogAuthor": false,
      "item_category": "comment",
      "like_counts": 364,
      "liked": false,
      "mark_type": 2,
      "match_ai_play_picture": false,
      "max_id": 0,
      "mid": "5361131371891111",
      "more_info": {
        "highlight_text": "共39条回复",
        "scheme": "sinaweibo://detailbulletincomment?comment_id=5361131371891111&is_show_bulletin=2",
        "text": "等人  共39条回复",
        "user_list": [
          {
            "allow_all_act_msg": false,
            "allow_all_comment": true,
            "audio_ability": 0,
            "auth_career": null,
            "auth_career_name": null,
            "auth_realname": null,
            "auth_status": 1,
            "avatar_hd": "https://tvax2.sinaimg.cn/crop.0.0.512.512.1024/006OnJj4ly8ga3mvypg9gj30e80e83yt.jpg?KID=imgbed,tva&Expires=1798357655&ssig=eCA%2BfTRYpn",
            "avatar_hd_pid": "006OnJj4ly8ga3mvypg9gj30e80e83yt",
            "avatar_large": "https://tvax2.sinaimg.cn/crop.0.0.512.512.180/006OnJj4ly8ga3mvypg9gj30e80e83yt.jpg?KID=imgbed,tva&Expires=1798357655&ssig=AMxKFbAMuB",
            "avatar_type": 0,
            "badge": {
              "acg_2024": 0,
              "aizi_2020": 0,
              "anniversary": 0,
              "ant_2019": 0,
              "aoyun_2021": 0,
              "aoyun_2024": 0,
              "article_visible": 0,
              "asiad_2018": 0,
              "avengers_2019": 0,
              "baokemeng_2022": 0,
              "baokemeng_2023": 0,
              "baoshilong_1": 0,
              "bawangchaji_2023": 0,
              "bawangchaji_2024": 0,
              "bddxrrdongaohui_2022": 0,
              "bind_taobao": 0,
              "biyeji_2021": 0,
              "biyeji_2022": 0,
              "biyeji_2023": 0,
              "biyeji_2024": 0,
              "biyeji_2025": 0,
              "brand_account_2021": 0,
              "cddyh_2020": 0,
              "ceshiicon_2022": 0,
              "changxiangsi_2024": 0,
              "china_2019": 0,
              "china_2019_2": 0,
              "china_2020": 0,
              "chunjiesheyingdasai_2023": 0,
              "cishan_2019": 0,
              "city_university": 0,
              "clock_in_ug": 0,
              "comment_source": 0,
              "companion_card": 0,
              "cuccidlam12_2021": 0,
              "cuccidlam20_2021": 0,
              "cuccidlam25_2021": 0,
              "cw_2025": 0,
              "cz_wed_2017": 0,
              "dailu_2021": 0
            },
            "badge_top": "",
            "basic_member": 0,
            "bi_followers_count": 0,
            "block_app": 0,
            "block_word": 0,
            "bluev_ad_ability": 0,
            "brand_ability": 0,
            "brand_account": 0,
            "chaohua_ability": 0,
            "city": "1000",
            "class": 1,
            "comment_display": 0,
            "cover_image_phone": "https://ww1.sinaimg.cn/crop.0.0.640.640.640/549d0121tw1egm1kjly3jj20hs0hsq4f.jpg",
            "created_at": "Tue May 09 17:53:10 +0800 2017",
            "credit_score": 80,
            "delete_mode_time": 0,
            "description": "",
            "domain": "",
            "ecommerce_ability": 0,
            "extend": {
              "mbprivilege": "0000000000000000000000000000000000000000000000000000000000000000",
              "privacy": {
                "img_search_disabled": 0,
                "mobile": 1
              }
            },
            "favourites_count": 1,
            "follow_me": false,
            "followers_count": 1,
            "followers_count_str": "1",
            "following": false,
            "friends_count": 59,
            "gender": "m",
            "geo_enabled": true
          }
        ]
      },
      "pic_num": 0,
      "readtimetype": "comment",
      "report_scheme": "sinaweibo://mpdialog?scheme=sinaweibo%3A%2F%2Fwbox%3Fid%3Dt8wto09182%26page%3Dpages%2Fcomplaint%2Fcomplaint%26comment%3D%25E6%25BC%2594%26nickname%3DHeyCalvi...",
      "restrictOperate": 0,
      "restrict_state": 0,
      "rid": "0_0_0_5243414985447304581_0_0_0",
      "rootid": 5361131371891111,
      "rootidstr": "5361131371891111",
      "source": "江苏",
      "source_allowclick": 0,
      "source_type": 4,
      "text": "演",
      "text_raw": "演",
      "total_number": 39,
      "url_objects": [],
      "user": {
        "avatar_hd": "https://tvax4.sinaimg.cn/crop.0.0.750.750.1024/00849J7Nly8gd35kz6u0pj30ku0kuaaw.jpg?KID=imgbed,tva&Expires=1798357655&ssig=ms0qWppnl4",
        "avatar_large": "https://tvax4.sinaimg.cn/crop.0.0.750.750.180/00849J7Nly8gd35kz6u0pj30ku0kuaaw.jpg?KID=imgbed,tva&Expires=1798357655&ssig=H4YSmguIJF",
        "cover_image_phone": "https://ww1.sinaimg.cn/crop.0.0.640.640.640/549d0121tw1egm1kjly3jj20hs0hsq4f.jpg",
        "description": "只待寒风过 与你赴山河",
        "domain": "",
        "follow_me": false,
        "followers_count": 23,
        "followers_count_str": "23",
        "following": false,
        "friends_count": 121,
        "gender": "m",
        "icon_list": [],
        "id": 7390486415,
        "idstr": "7390486415",
        "location": "江苏",
        "mbrank": 0,
        "mbtype": 0,
        "pc_new": 7,
        "planet_video": true,
        "profile_image_url": "https://tvax4.sinaimg.cn/crop.0.0.750.750.50/00849J7Nly8gd35kz6u0pj30ku0kuaaw.jpg?KID=imgbed,tva&Expires=1798357655&ssig=kEk0mmzjHv",
        "profile_url": "/u/7390486415",
        "screen_name": "HeyCalvinn",
        "status_total_counter": {
          "comment_cnt": "8",
          "like_cnt": "27",
          "repost_cnt": "3",
          "total_cnt": "38",
          "total_cnt_format": 38
        },
        "statuses_count": 250,
        "svip": 0,
        "url": "",
        "user_ability": 2097152,
        "v_plus": 0,
        "verified": false,
        "verified_type": -1,
        "vvip": 0,
        "weihao": ""
      }
    }
  ],
  "filter_group": [
    {
      "isDefault": 1,
      "param": "flow=0",
      "scheme": "",
      "title": "按热度"
    }
  ],
  "max_id": 138896286380066,
  "ok": 1,
  "rootComment": [],
  "tip_msg": "",
  "total_number": 872,
  "trendsText": "已加载全部评论"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique numerical identifier for the comment. |
| `data[].created_at` | Timestamp indicating when the comment was posted. |
| `data[].floor_number` | Sequential position of the comment within the thread. |
| `data[].like_counts` | Total number of likes the comment has received. |
| `data[].more_info.highlight_text` | Text summary of total replies associated with the comment. |
| `data[].more_info.user_list[].avatar_hd` | High-definition profile avatar image URL for a replying user. |
| `data[].max_id` | Pagination cursor value for fetching the next page of replies. |

### Notes

- The `oid` parameter requires the full video object identifier, including the `1034:` prefix.
- Leave `max_id` empty on the first query; an empty string or zero in the response indicates no further results.
- The `count` parameter accepts integers between 1 and 20, though the returned item total can differ.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/web-v2/video-comments.json`](../../../../catalog/models/weibo/web-v2/video-comments.json) · Store page: https://www.sandbase.ai/model/weibo/web-v2/video-comments
