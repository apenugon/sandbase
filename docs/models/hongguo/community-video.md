# Hongguo Short Drama Fan Video Details API: pricing, parameters and code examples

`hongguo/community-video` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fcommunity-video#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata and metrics for a single Hongguo fan-made video using its ID or community web link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcommunity-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcommunity-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/community-video", "url": "https://hongguoduanju.com/community/pugc/7695342755081374745"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/community-video', {'url': 'https://hongguoduanju.com/community/pugc/7695342755081374745'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/community-video", {
  "url": "https://hongguoduanju.com/community/pugc/7695342755081374745"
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
	result, err := c.Run(ctx, "hongguo/community-video", sandbase.Params{
		"url": "https://hongguoduanju.com/community/pugc/7695342755081374745",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/community-video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The fan-made video to read: its ID (the id on community_videos rows) or a community link such as https://hongguoduanju.com/community/pugc/7696732123104824382. Other forms are rejected.  |

## Details

Retrieve detailed information for a single Hongguo community video, including its title, duration, like count, and author profile. The endpoint also reports the associated short drama series along with their episode counts and hotness scores. Input requires a numeric video ID or a direct community video URL.

### Use cases

- Track engagement metrics such as likes and bookmarks for user-generated drama clips.
- Identify which official drama series are featured in community video highlights.
- Monitor video lengths and posting activity for specific fan content creators.
- Map community video identifiers to official drama IDs and popularity scores.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/community-video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/community/pugc/7695342755081374745"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The fan-made video to read: its ID (the id on community_videos rows) or a community link such as https://hongguoduanju.com/community/pugc/7696732123104824382. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community_video",
  "platform": "hongguo",
  "results": {
    "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/tos-cn-i-1yzifmftcy/12fcd478a47544dbb8c1a105acdbb2ed~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800902...",
    "author_id": "200549564161556",
    "author_name": "用户20054956",
    "bookmark_count": 352,
    "collected_at": "2026-12-27T08:40:24+00:00",
    "duration_sec": 158.8,
    "duration_seconds": 158.8,
    "id": "7695342755081374745",
    "like_count": 189,
    "platform": "hongguo",
    "series": [
      {
        "cover_url": "https://p6-novel.byteimg.com/novel-pic/8fea68839892c6c274c91cc22ec5439b~tplv-shrink:640:0.image",
        "episode_count": 97,
        "hot_score": 43558123,
        "id": "7694713708240440345",
        "title": "我本四十岁，再回金融圈",
        "url": "https://hongguoduanju.com/detail?series_id=7694713708240440345"
      }
    ],
    "thumbnail_url": "https://p3-novel.byteimg.com/novel-pic/p2o131a8ab0b47147023f9dbcf10c51f5a2~tplv-shrink:640:0.image",
    "title": "绝不交出陆家！《我本四十岁，再回金融圈》",
    "type": "video",
    "url": "https://hongguoduanju.com/community/pugc/7695342755081374745"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the community video. |
| `results.title` | Full title of the fan-made video. |
| `results.duration_sec` | Total duration of the video in seconds. |
| `results.like_count` | Number of likes received by the video. |
| `results.bookmark_count` | Number of times users saved or bookmarked the video. |
| `results.author_name` | Display name of the video creator. |
| `results.series[].id` | Unique identifier of the referenced short drama series. |
| `results.series[].title` | Title of the referenced short drama series. |
| `results.series[].hot_score` | Popularity metric score for the referenced drama series. |

### Notes

- Accepts either a raw video ID or a full URL formatted as https://hongguoduanju.com/community/pugc/<id>.
- View counts and comment counts are excluded from this response.
- Requests using unrecognized URL patterns or invalid video IDs are rejected.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/community-video.json`](../../../catalog/models/hongguo/community-video.json) · Store page: https://www.sandbase.ai/model/hongguo/community-video
