# Bilibili Video Rankings API: pricing, parameters and code examples

`bilibili/ranking` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Franking#inspect)

**Price:** $0.009959 per run in this example (actual price may vary) · **Modes:** sync

Retrieve ranked lists of top-performing videos across Bilibili by category and board type.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009959 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009959)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Franking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Franking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/ranking", {});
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
	result, err := c.Run(ctx, "bilibili/ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rank_type` | string |  | Which board: all (default), origin (original works) or rookie (new uploaders).  |
| `category_id` | integer |  | Section ID; 0 (the whole site) when left out. Common ones: 0 all, 1 animation, 3 music, 4 games, 5 entertainment, 36 knowledge, 119 kichiku, 129 dance, 155 fashion, 160 life, 181 film and TV, 188 tech, 211 food, 217…  |

## Details

This endpoint returns current video leaderboards on Bilibili, covering engagement metrics, author metadata, and video details. Users can filter rankings by content section or choose specific boards such as all videos, original works, or new uploaders. Omitting parameters returns top rankings across the entire platform.

### Use cases

- Track top-performing videos and trends across specific content categories such as gaming or animation.
- Monitor breakout videos from emerging creators using the rookie board filter.
- Analyze engagement metrics such as view, like, coin, and danmaku counts among leading videos.
- Feed content discovery dashboards with daily top videos from Bilibili.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | integer | No | Section ID; 0 (the whole site) when left out. Common ones: 0 all, 1 animation, 3 music, 4 games, 5 entertainment, 36 knowledge, 119 kichiku, 129 dance, 155 fashion, 160 life, 181 film and TV, 188 tech, 211 food, 217 animals, 223 cars, 234 sports. A section Bilibili does not rank returns an empty result. |
| `rank_type` | string | No | Which board: all (default), origin (original works) or rookie (new uploaders). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ranking",
  "count": 100,
  "platform": "bilibili",
  "results": [
    {
      "aid": "117839121875959",
      "author_avatar_url": "https://i1.hdslb.com/bfs/face/66dc9c2873a7bc4bae5bc9a05f3dfa373c470b19.jpg",
      "author_id": "399489136",
      "author_name": "正橘级",
      "author_url": "https://space.bilibili.com/399489136",
      "category": "鬼畜综合",
      "category_id": "2063",
      "cid": "44722291897",
      "coin_count": 340056,
      "comment_count": 12028,
      "danmaku_count": 9886,
      "duration_sec": 300,
      "duration_seconds": 300,
      "duration_text": "5:00",
      "favorite_count": 220589,
      "id": "BV1ZfSszkEgj",
      "ip_location": "北京",
      "is_original": false,
      "like_count": 640977,
      "part_count": 1,
      "platform": "bilibili",
      "posted_at": "2026-12-24T03:22:57+00:00",
      "rank": 1,
      "ranking_note": "根据稿件内容质量、近期的数据综合展示，动态更新",
      "share_count": 80206,
      "text": "内容仅供娱乐，提前预祝新年快乐",
      "thumbnail_url": "https://i1.hdslb.com/bfs/archive/47325f1c7f0b92c7075af362bd09a4e63fdf0f6f.jpg",
      "title": "2027春晚小品《心病》- 烂梗篇",
      "url": "https://www.bilibili.com/video/BV1ZfSszkEgj",
      "view_count": 3457477
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of video items returned in the ranking list. |
| `results[].rank` | Numerical position of the video on the leaderboard. |
| `results[].id` | Unique Bilibili video identifier (BV ID). |
| `results[].title` | Title of the video. |
| `results[].author_name` | Name of the content creator. |
| `results[].view_count` | Total number of views recorded for the video. |
| `results[].like_count` | Total number of likes given to the video. |
| `results[].coin_count` | Total number of user coins awarded to the video. |
| `results[].danmaku_count` | Total count of timed on-screen comments. |
| `results[].posted_at` | Timestamp showing when the video was uploaded in ISO 8601 format. |

### Notes

- Setting category_id to 0 or leaving it empty returns site-wide rankings.
- Sections that Bilibili does not evaluate for rankings return an empty results array.
- The rank_type field accepts 'all' for general rankings, 'origin' for original content, and 'rookie' for new creators.

### Pricing

$0.009959 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/ranking.json`](../../../catalog/models/bilibili/ranking.json) · Store page: https://www.sandbase.ai/model/bilibili/ranking
