# Weibo Channel Videos API: pricing, parameters and code examples

`weibo/channel-videos` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fchannel-videos#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List videos from a specified Weibo video channel or sub-channel ordered by popularity or recency. Requires a numeric channel identifier and supports cursor-based pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fchannel-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fchannel-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/channel-videos", "channel_id": "4379553934581913"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/channel-videos', {'channel_id': '4379553934581913'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/channel-videos", {
  "channel_id": "4379553934581913"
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
	result, err := c.Run(ctx, "weibo/channel-videos", sandbase.Params{
		"channel_id": "4379553934581913",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/channel-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the videos: popular (what a channel gives when you leave it out, about 12 per page) or newest (up to 20 per page). Sub-channels have only newest, and popular on them returns an empty list. An unknown value…  |
| `channel_id` | string | yes | The channel or sub-channel to read: the id of a video_channels row or of an item in its sub_channels, such as 4379553934581913 for food. A value that is not all digits returns 422.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same channel_id and sort. Each page is one call. Weibo picks the popular list fresh each…  |

## Details

This endpoint returns video posts belonging to a given Weibo video channel or sub-channel. It requires a numeric channel ID and accepts an optional sort mode and pagination token. Results provide video post IDs, text captions, author profiles, durations, and play counts.

### Use cases

- Track top-performing video content within specific category channels like food or gaming.
- Gather recent video post IDs and descriptions for category-level content archives.
- Monitor view count metrics across different topic sub-channels.
- Identify prominent creators and verified organizations active in a designated channel.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/channel-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"channel_id": "4379553934581913"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `channel_id` | string | Yes | The channel or sub-channel to read: the id of a video_channels row or of an item in its sub_channels, such as 4379553934581913 for food. A value that is not all digits returns 422. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same channel_id and sort. Each page is one call. Weibo picks the popular list fresh each time, so you can keep paging. Tokens last 24 hours. |
| `sort` | string | No | Order of the videos: popular (what a channel gives when you leave it out, about 12 per page) or newest (up to 20 per page). Sub-channels have only newest, and popular on them returns an empty list. An unknown value returns 422. Start again from the first page after changing it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel_videos",
  "count": 12,
  "next_page_token": "pt1.LzyFYP95Bnziz_P-TUYwwAww1JEopzOyRXYCmLVbc6qhOt5sKw8qs67UkgH3JR6F2JcYE1A0S6bvKP73KNP-y2YmoGr8C006F9xI00YFkMYVNLy9DQ9TSTbILucwXSr6e2wSVOkzW9kHNWIYC6gy9IIdI...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "weibo",
  "results": [
    {
      "author_avatar_url": "https://tvax3.sinaimg.cn/thumbnail/008EvBTbly8ij8shjllgpj30u00u0q5h.jpg?KID=imgbed,tva&Expires=1798394397&ssig=3i0aYlqoeH",
      "author_name": "TM_只吃一口",
      "author_username": "TM_只吃一口",
      "author_verified": true,
      "author_verified_type": "personal",
      "cover_image_url": "https://wx4.sinaimg.cn/nmw690/008EvBTbgy1ikdkcdl9elj30qo0ezdi4.jpg",
      "duration_sec": 23,
      "duration_seconds": 23,
      "id": "5380132006010835",
      "mblogid": "RxCBapdGX",
      "platform": "weibo",
      "play_count": 3048,
      "posted_at": "2026-12-25T13:54:51+00:00",
      "text": "他想吃它，他想吃他，懂？",
      "url": "https://weibo.com/detail/5380132006010835",
      "video_id": "5380131699490852",
      "video_oid": "1034:5380131699490852"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of video entries returned in the current response page. |
| `next_page_token` | Pagination token to pass as page_token in the following call to fetch the next set of results. |
| `results[].id` | Unique status post identifier on Weibo. |
| `results[].author_name` | Display name of the account that shared the video. |
| `results[].duration_seconds` | Runtime of the video in seconds. |
| `results[].play_count` | Estimated total video views, rounded by Weibo once exceeding 10,000. |
| `results[].text` | Status text and description accompanying the video. |
| `results[].url` | Canonical web URL pointing to the video post detail page. |

### Notes

- The channel_id parameter must contain only digits, or the server returns a 422 status.
- Sub-channels only support newest sort; requesting popular on a sub-channel yields an empty list.
- Page tokens remain valid for 24 hours and must be accompanied by the same channel_id and sort parameters.
- Items exclude video stream URLs, author UIDs, and interaction counts; query the specific video endpoint using id for full details.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/channel-videos.json`](../../../catalog/models/weibo/channel-videos.json) · Store page: https://www.sandbase.ai/model/weibo/channel-videos
