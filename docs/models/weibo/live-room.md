# Weibo Live Stream Details API: pricing, parameters and code examples

`weibo/live-room` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Flive-room#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata and metrics for a single Weibo live broadcast using its room link or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Flive-room#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Flive-room#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/live-room", "url": "https://weibo.com/l/wblive/p/show/1022:2321325379672191402030"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/live-room', {'url': 'https://weibo.com/l/wblive/p/show/1022:2321325379672191402030'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/live-room", {
  "url": "https://weibo.com/l/wblive/p/show/1022:2321325379672191402030"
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
	result, err := c.Run(ctx, "weibo/live-room", sandbase.Params{
		"url": "https://weibo.com/l/wblive/p/show/1022:2321325379672191402030",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/live-room` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A live room link, such as https://weibo.com/l/wblive/p/show/1022:2321325379672191402030, or the live_room_id of a live_rooms row. Anything else returns 422.  |

## Details

This endpoint retrieves details about a Weibo live room, including host profile information, scheduled times, broadcast status, and engagement counters. Active broadcasts supply live stream feeds, while completed streams provide recorded playback links if retained by the host. Requests require a full live room URL or a specific live room identifier.

### Use cases

- Track cumulative viewer counts and engagement metrics across influencer live broadcasts.
- Verify whether a targeted live session is scheduled, currently on air, or finished.
- Fetch replay stream links for archived broadcasts to support video content review.
- Collect host verification status and follower numbers for live commerce accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/live-room" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://weibo.com/l/wblive/p/show/1022:2321325379672191402030"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A live room link, such as https://weibo.com/l/wblive/p/show/1022:2321325379672191402030, or the live_room_id of a live_rooms row. Anything else returns 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "live_room",
  "platform": "weibo",
  "results": {
    "author_avatar_url": "https://tvax1.sinaimg.cn/crop.0.0.996.996.1024/006wFC30ly8gdjvopi7vbj30ro0ro3z1.jpg?KID=imgbed,tva&Expires=1798394397&ssig=FoYcF8qJPv",
    "author_follower_count": 84179,
    "author_id": "5979557450",
    "author_name": "135编辑器",
    "author_username": "135编辑器",
    "author_verified": true,
    "author_verified_type": "organization",
    "comment_count": 0,
    "cover_image_url": "https://wx2.sinaimg.cn/large/006wFC30ly8ikc00avpyij30yi0jf40a.jpg",
    "ended_at": "2026-12-24T08:31:49+00:00",
    "height": 720,
    "is_live": false,
    "like_count": 0,
    "live_room_id": "1022:2321325379672191402030",
    "platform": "weibo",
    "post_id": "5379672934449506",
    "post_url": "https://weibo.com/5979557450/RxqEJiFwe",
    "replay_url": "https://live.video.weibocdn.com/5379672187865024_index.m3u8",
    "repost_count": 0,
    "started_at": "2026-12-24T07:30:40+00:00",
    "status": "ended",
    "title": "科技月：AI批量生图进阶指南",
    "total_viewer_count": 40,
    "url": "https://weibo.com/l/wblive/p/show/1022:2321325379672191402030",
    "width": 1280
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.live_room_id` | Unique identifier assigned to the live broadcast room. |
| `results.title` | Title of the live broadcast session. |
| `results.status` | Current state of the stream, showing scheduled, live, or ended. |
| `results.is_live` | Boolean indicator that is true when the broadcast is currently on air. |
| `results.total_viewer_count` | Cumulative total of unique views recorded since the stream began. |
| `results.started_at` | Timestamp indicating when the broadcast began. |
| `results.ended_at` | Timestamp indicating when the broadcast concluded. |
| `results.replay_url` | Direct URL to the recorded stream file if preserved by the host. |
| `results.author_name` | Display name of the user or organization hosting the stream. |

### Notes

- Pass either a complete live room URL or a live_room_id string in the request.
- Any input value that is not a valid room URL or room identifier returns an HTTP 422 error.
- Total viewer count measures cumulative viewers across the broadcast duration, not concurrent viewers.
- Replay links are only present for ended broadcasts where the host saved the recording.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/live-room.json`](../../../catalog/models/weibo/live-room.json) · Store page: https://www.sandbase.ai/model/weibo/live-room
