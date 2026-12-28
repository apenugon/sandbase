# Hongguo Short Drama Post Details API: pricing, parameters and code examples

`hongguo/post` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fpost#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve content, engagement metrics, and referenced drama series for a specific Hongguo community post or video using its ID or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fpost#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fpost#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/post", "url": "https://hongguoduanju.com/community/post/7662762072404689470"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/post', {'url': 'https://hongguoduanju.com/community/post/7662762072404689470'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/post", {
  "url": "https://hongguoduanju.com/community/post/7662762072404689470"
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
	result, err := c.Run(ctx, "hongguo/post", sandbase.Params{
		"url": "https://hongguoduanju.com/community/post/7662762072404689470",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The community post or fan-made video: its ID (the id of a community_feed row) or a Hongguo community link, https://hongguoduanju.com/community/post/<ID> for a post or /community/pugc/<ID> for a video. Other forms are…  |

## Details

This endpoint returns detailed data for a single Hongguo community post or fan-made video, including its author details, full text, hashtags, and engagement counts. It also provides structured entries for any short drama series listed within the post, complete with their individual view counts and popularity scores. Queries require either a post or video ID or a direct Hongguo community URL.

### Use cases

- Track user-curated drama recommendation lists and watchlists on Hongguo.
- Analyze engagement metrics such as likes, bookmarks, and comments across community posts.
- Extract drama titles and identifiers linked inside community review posts.
- Monitor community hashtags and commentary around specific short drama releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/community/post/7662762072404689470"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The community post or fan-made video: its ID (the id of a community_feed row) or a Hongguo community link, https://hongguoduanju.com/community/post/<ID> for a post or /community/pugc/<ID> for a video. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post",
  "platform": "hongguo",
  "results": {
    "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/tos-cn-i-1yzifmftcy/79c2723d26204d1ead8c5e534ca2159e~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800897...",
    "author_id": "4126892095975795",
    "author_name": "羽漫",
    "bookmark_count": 52,
    "collected_at": "2026-12-27T08:40:28+00:00",
    "comment_count": 5,
    "hashtags": [
      "红果追剧最前线"
    ],
    "id": "7662762072404689470",
    "like_count": 42,
    "platform": "hongguo",
    "posted_at": "2026-07-15T16:07:53+00:00",
    "series": [
      {
        "cover_url": "https://p6-novel.byteimg.com/novel-pic/33129e61a014c01a7a3a455633f98886~tplv-shrink:640:0.image",
        "episode_count": 84,
        "hot_score": 32693711,
        "id": "7660448632264477720",
        "is_finished": true,
        "title": "开局青云宗主召唤大帝境老祖（第四季）",
        "url": "https://hongguoduanju.com/detail?series_id=7660448632264477720",
        "view_count": 57683
      }
    ],
    "text": "第四季来啦！（7月第三周上新精选漫剧清单 又来一大波第四季！ 高质高能高人气精品爽漫放心追！ 制作水平越来越高了，期待他们的第五季！ #红果追剧最前线 #追剧清单大公开 #用红果记录追剧历程 #关注我一起追剧 #一看就入迷系列",
    "thumbnail_url": "https://p3-reading-sign.fqnovelpic.com/tos-cn-i-1yzifmftcy/b1ca5acc8e2c465fb91384363b36b0ca~tplv-s85hriknmn-jpeg.jpeg?lk3s=afabcc2b&x-expires=1800902424&x-si...",
    "title": "第四季来啦！（7月第三周上新精选漫剧清单",
    "type": "post",
    "url": "https://hongguoduanju.com/community/post/7662762072404689470"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Title of the community post or video. |
| `results.text` | Full text body of the community post. |
| `results.hashtags[]` | Topic hashtag included within the post content. |
| `results.like_count` | Total count of likes received by the post. |
| `results.bookmark_count` | Total count of times users bookmarked the post. |
| `results.series[].title` | Name of a drama series featured in the post. |
| `results.series[].view_count` | Recorded view count of the featured drama series. |
| `results.series[].hot_score` | Popularity heat score assigned to the featured drama series. |

### Notes

- The url parameter accepts a raw numeric ID or a full link formatted as https://hongguoduanju.com/community/post/<ID> or https://hongguoduanju.com/community/pugc/<ID>.
- Links with other URL paths or formats are rejected by the API.
- The series array returns entries only when the post explicitly references or indexes short drama titles.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/post.json`](../../../catalog/models/hongguo/post.json) · Store page: https://www.sandbase.ai/model/hongguo/post
