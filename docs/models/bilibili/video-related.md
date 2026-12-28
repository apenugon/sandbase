# Bilibili Related Videos API: pricing, parameters and code examples

`bilibili/video-related` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fvideo-related#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve recommended and related videos for a given Bilibili video URL or BV ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fvideo-related#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fvideo-related#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/video-related", "url": "https://www.bilibili.com/video/BV1uv411q7Mv"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/video-related', {'url': 'https://www.bilibili.com/video/BV1uv411q7Mv'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/video-related", {
  "url": "https://www.bilibili.com/video/BV1uv411q7Mv"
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
	result, err := c.Run(ctx, "bilibili/video-related", sandbase.Params{
		"url": "https://www.bilibili.com/video/BV1uv411q7Mv",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/video-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Bilibili video link such as https://www.bilibili.com/video/<BV ID>, or the BV ID itself. All related videos come back in one call.  |

## Details

This endpoint extracts related video recommendations linked to a specific Bilibili video. Users provide a complete video URL or a standalone BV identifier. It returns video metadata, author profiles, and engagement statistics such as views, coins, and likes.

### Use cases

- Discover content clusters and topic trends related to a specific video.
- Build recommendation trees by traversing related video networks.
- Analyze competitor audience engagement across similar video topics.
- Track similar video metrics and interaction rates for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/video-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.bilibili.com/video/BV1uv411q7Mv"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Bilibili video link such as https://www.bilibili.com/video/<BV ID>, or the BV ID itself. All related videos come back in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video_related",
  "count": 40,
  "platform": "bilibili",
  "results": [
    {
      "aid": "116936507661670",
      "author_avatar_url": "https://i1.hdslb.com/bfs/face/564c0c3df85b10c75dca6c1bb9270f5425eada44.jpg",
      "author_id": "3546666407824093",
      "author_name": "小小的阿依",
      "author_url": "https://space.bilibili.com/3546666407824093",
      "category": "沙盒类",
      "category_id": "2078",
      "cid": "40051803394",
      "coin_count": 26,
      "comment_count": 54,
      "danmaku_count": 7,
      "duration_sec": 44,
      "duration_seconds": 44,
      "duration_text": "0:44",
      "favorite_count": 1016,
      "id": "BV1mnNo6XEyU",
      "ip_location": "山东",
      "is_original": false,
      "like_count": 1013,
      "part_count": 1,
      "platform": "bilibili",
      "posted_at": "2026-07-17T17:34:04+00:00",
      "share_count": 14,
      "thumbnail_url": "https://i1.hdslb.com/bfs/archive/083a3018bbae1b194e22d551cf0f97bbf0d941ce.jpg",
      "title": "梦想小镇|便利店",
      "url": "https://www.bilibili.com/video/BV1mnNo6XEyU",
      "view_count": 26557
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of related videos returned in the response. |
| `results[].id` | The unique BV string identifier of the related video. |
| `results[].title` | The title of the related video. |
| `results[].url` | The direct web link to the related video. |
| `results[].author_name` | The display name of the creator. |
| `results[].view_count` | The total count of video views. |
| `results[].danmaku_count` | The number of timed on-screen comments attached to the video. |
| `results[].coin_count` | The total number of platform coins awarded to the video. |
| `results[].posted_at` | The ISO timestamp indicating when the video became available. |

### Notes

- Accepts either a full Bilibili video URL or a standalone BV identifier.
- Returns all related videos in a single call without separate pagination parameters.
- Provides interaction metrics including likes, favorites, shares, and danmaku counts.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/video-related.json`](../../../catalog/models/bilibili/video-related.json) · Store page: https://www.sandbase.ai/model/bilibili/video-related
