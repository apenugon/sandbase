# Weibo Account Super Topic API: pricing, parameters and code examples

`weibo/user-super-topics` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fuser-super-topics#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get the dedicated super topic fan community for a Weibo account using its user ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fuser-super-topics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fuser-super-topics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/user-super-topics", "user_id": "1195054531"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/user-super-topics', {'user_id': '1195054531'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/user-super-topics", {
  "user_id": "1195054531"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "weibo/user-super-topics", sandbase.Params{
		"user_id": "1195054531",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/user-super-topics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `user_id` | string | yes | Numeric Weibo UID, or a profile link that contains /u/<UID>. Nicknames are not accepted and return 422; look them up first with user_search. It returns the super topic about this account, at most one.  |

## Details

This endpoint returns the dedicated super topic community associated with a specified Weibo user ID or profile URL. Returned data includes community metadata such as member counts, descriptions, up to two featured posts, and trending community posts. Accounts that do not have an associated super topic return an empty results list.

### Use cases

- Monitor fan community growth and member counts for designated creator profiles.
- Extract featured announcements and trending community posts tied to brand accounts.
- Track community descriptions and forum guidelines across verified public figures.
- Analyze popular fan-submitted content and interactions within an account's primary forum.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/user-super-topics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "1195054531"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Numeric Weibo UID, or a profile link that contains /u/<UID>. Nicknames are not accepted and return 422; look them up first with user_search. It returns the super topic about this account, at most one. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_super_topics",
  "count": 1,
  "platform": "weibo",
  "results": [
    {
      "description": "欢迎大家讨论动植物、自然观察、博物阅读等话题。请勿发布违规内容或无意义水贴，请勿在本超话宣推不相关内容！",
      "featured_posts": [
        {
          "author_avatar_url": "https://tvax2.sinaimg.cn/crop.0.0.1080.1080.1024/499d3692ly8i6y1leuc98j20u00u0q4l.jpg?KID=imgbed,tva&Expires=1798394392&ssig=Fh7fTXNhU9",
          "author_id": "1235039890",
          "author_name": "寧缺毋濫5134",
          "author_username": "寧缺毋濫5134",
          "author_verified": true,
          "author_verified_type": "personal",
          "comment_count": 9,
          "cover_image_url": "https://wx3.sinaimg.cn/orj480/499d3692gy1i87vlfk4yxj20u00gvq4s.jpg",
          "device": "大国重器的HarmonyOS设备",
          "duration_sec": 149,
          "hashtags": [
            "全网热点共创计划"
          ],
          "id": "5243105394562185",
          "ip_location": "广东",
          "is_long_text": false,
          "is_pinned": false,
          "is_repost": false,
          "is_truncated": false,
          "like_count": 24,
          "links": [
            "https://video.weibo.com/show?fid=1034:5242966457909276"
          ],
          "links_detail": [
            {
              "short_url": "http://t.cn/AXUhvlU3",
              "title": "寧缺毋濫5134的微博视频",
              "url": "https://video.weibo.com/show?fid=1034:5242966457909276"
            }
          ],
          "mblogid": "Qi5mPj8PD",
          "platform": "weibo",
          "play_count": 1663,
          "posted_at": "2025-12-12T11:00:01+00:00",
          "repost_count": 1,
          "text": "东北虎野性的呼唤，雪地里的捕猎高手，森林真正的主人[赞]#全网热点共创计划##东北虎王##捕猎能手# http://t.cn/AXUhvlU3",
          "type": "post",
          "url": "https://weibo.com/1235039890/Qi5mPj8PD",
          "video_id": "5242966457909276",
          "video_url": "https://f.video.weibocdn.com/u0/EHQ95uSygx08tGyUN2Ig01041201N1R00E010.mp4?label=mp4_720p&template=1048x588.25.0&ori=0&ps=1CwnkDw1GXwCQx&Expires=1798387192&ss..."
        }
      ],
      "hot_posts": [
        {
          "author_avatar_url": "https://tvax1.sinaimg.cn/crop.0.0.1080.1080.1024/a252151fly8hnp3cc85mfj20u00u0adi.jpg?KID=imgbed,tva&Expires=1798394392&ssig=frIUovtjwX",
          "author_id": "2723288351",
          "author_name": "忆成风之翼TTS",
          "author_username": "忆成风之翼TTS",
          "author_verified": false,
          "comment_count": 5,
          "device": "荣耀X50",
          "hashtags": [
            "忆丶自然笔记"
          ],
          "id": "5380624840131791",
          "image_count": 2,
          "image_urls": [
            "https://wx1.sinaimg.cn/large/a252151fly1ikf18p30cbj21h11yr1ky.jpg"
          ],
          "ip_location": "安徽",
          "is_long_text": false,
          "is_pinned": false,
          "is_repost": false,
          "is_truncated": false,
          "like_count": 2,
          "mblogid": "RxPq40yhF",
          "platform": "weibo",
          "posted_at": "2026-12-26T22:33:12+00:00",
          "repost_count": 0,
          "text": "#忆丶自然笔记# 『早安自然』【传奇耐杀王】昨天下午看到一只毛毛虫，居然还活着！\n应该是毛健夜蛾幼虫，也叫葱兰夜蛾，主要就是吃葱莲叶子的，经历了前段时间的两场大雪和那么低的温度，居然都没死，你就说坚挺不吧！",
          "type": "post",
          "url": "https://weibo.com/2723288351/RxPq40yhF"
        }
      ],
      "icon_url": "https://wx1.sinaimg.cn/thumbnail/8b6dd8a0gy1gdiwdg3ip7j20u00u3wk3.jpg",
      "id": "100808243f656841134dc1869dacfd86c16b9d",
      "member_count": 363000,
      "member_count_label": "36.3万",
      "name": "博物杂志",
      "platform": "weibo",
      "url": "https://weibo.com/p/100808243f656841134dc1869dacfd86c16b9d/super_index"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the super topic. |
| `results[].name` | Display title of the super topic community. |
| `results[].description` | Official community rules and topic description text. |
| `results[].member_count` | Total member count as rounded by Weibo. |
| `results[].member_count_label` | Original text label representing the member count. |
| `results[].featured_posts[].text` | Post content of a featured community entry. |
| `results[].hot_posts[].like_count` | Total number of likes on a trending community post. |
| `results[].url` | Direct URL to the super topic web page. |

### Notes

- Input requires a numeric Weibo UID or a profile URL containing /u/<UID>; user nicknames are not accepted.
- Returns at most one super topic matching the subject account, returning an empty list if none exists.
- Setting the limit parameter restricts the maximum count of returned entries but does not fetch additional records.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/user-super-topics.json`](../../../catalog/models/weibo/user-super-topics.json) · Store page: https://www.sandbase.ai/model/weibo/user-super-topics
