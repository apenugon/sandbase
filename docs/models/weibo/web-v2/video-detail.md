# Weibo Video Details API: pricing, parameters and code examples

`weibo/web-v2/video-detail` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/weibo.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fweb-v2%2Fvideo-detail#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieve metadata, author information, and direct stream links for a Weibo video using its object ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fweb-v2%2Fvideo-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fweb-v2%2Fvideo-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/web-v2/video-detail", "oid": "1034:5360735161876496"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/web-v2/video-detail', {'oid': '1034:5360735161876496'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/web-v2/video-detail", {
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
	result, err := c.Run(ctx, "weibo/web-v2/video-detail", sandbase.Params{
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

Same call via the path form: `POST /v1/api/weibo/web-v2/video-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `oid` | string | yes | Full video object ID, including the 1034: prefix  |

## Details

Retrieve video details, engagement metrics, and playback links across multiple resolutions from Weibo. The request requires a full video object ID prefixed with 1034:. The response includes video attributes, creator profiles, and direct MP4 URLs.

### Use cases

- Extract direct MP4 video stream links across available quality levels.
- Inspect engagement metrics such as play counts, repost counts, and comment totals.
- Map video object identifiers to their parent Weibo post IDs.
- Collect creator details including nickname, avatar, follower counts, and verification status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/web-v2/video-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"oid": "1034:5360735161876496"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `oid` | string | Yes | Full video object ID, including the 1034: prefix |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": "100000",
  "data": {
    "Component_Play_Playinfo": {
      "ai_tag_info": false,
      "aigc_live_split": null,
      "allow_comment": false,
      "attitude": false,
      "attitude_dynamic_adid": "",
      "attitudes_count": 14935,
      "author": "长成一棵发财树",
      "author_id": 6035224571,
      "avatar": "//tvax4.sinaimg.cn/small/006ArbBNly8ijynpn8j7yj30u00u00vt.jpg?KID=imgbed,tva&Expires=1798357653&ssig=N47Yl2QIAW",
      "comment_manage_info": {
        "approval_comment_type": 0,
        "comment_anon_type": 0,
        "comment_permission_type": -1,
        "comment_sort_type": 0
      },
      "comments_count": "1,236",
      "cooperate_video": 0,
      "cover_image": "//wx1.sinaimg.cn/orj480/006ArbBNly1iinl1t2jxsj30k00zkwgy.jpg",
      "date": "1月前",
      "display_duration": null,
      "drama_license": null,
      "duration": "1:43",
      "duration_time": 103.003,
      "followers_count": "8.4万",
      "gov_like_icon_data": null,
      "id": "1034:5360735161876496",
      "idstr": "1034:5360735161876496",
      "ip_info_str": "发布于 四川",
      "is_contribution": 0,
      "is_follow": false,
      "is_paid": false,
      "is_pay_audio": 0,
      "is_show_bulletin": 2,
      "live": false,
      "manual_split": null,
      "media_id": 5360735161876496,
      "mid": 5360752028288096,
      "nickname": "长成一棵发财树",
      "object_type": "video",
      "oid": "1034:5360735161876496",
      "play_count": "1,652万",
      "play_start": 0,
      "play_start_time": 0,
      "real_date": 1793582323,
      "reposts_count": "1,112"
    }
  },
  "msg": "succ"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.Component_Play_Playinfo.title` | Title assigned to the video. |
| `data.Component_Play_Playinfo.cover_image` | URL pointing to the video preview thumbnail image. |
| `data.Component_Play_Playinfo.duration` | Formatted duration of the video in minutes and seconds. |
| `data.Component_Play_Playinfo.stream_url` | Default direct MP4 video stream link. |
| `data.Component_Play_Playinfo.urls` | Dictionary of available resolution labels paired with direct stream URLs. |
| `data.Component_Play_Playinfo.mid` | Numeric identifier for the associated Weibo post. |
| `data.Component_Play_Playinfo.author` | Nickname of the creator who shared the video. |
| `data.Component_Play_Playinfo.play_count` | Total playback count formatted as a localized string. |

### Notes

- The oid input must include the full identifier with the 1034: prefix.
- For standard post URLs, extract data.page_info.object_id from the post details response to use as the oid.
- Direct video stream URLs in stream_url and urls contain temporary signature tokens with expiration times.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/web-v2/video-detail.json`](../../../../catalog/models/weibo/web-v2/video-detail.json) · Store page: https://www.sandbase.ai/model/weibo/web-v2/video-detail
