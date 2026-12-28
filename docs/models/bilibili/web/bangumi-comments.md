# Bilibili Bangumi Episode Comments API: pricing, parameters and code examples

`bilibili/web/bangumi-comments` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fbangumi-comments#inspect)

**Price:** $0.001 per call · **Modes:** sync

Get public comments and replies for a Bilibili bangumi episode using its numeric episode ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fbangumi-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fbangumi-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/bangumi-comments", "ep_id": 733316}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/bangumi-comments', {'ep_id': 733316})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/bangumi-comments", {
  "ep_id": 733316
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
	result, err := c.Run(ctx, "bilibili/web/bangumi-comments", sandbase.Params{
		"ep_id": 733316,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/bangumi-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mode` | integer |  | Sort: 3 hot, 2 time  |
| `ep_id` | integer | yes | Digits after ep in the episode URL  |
| `pagination_str` | string |  | Pagination JSON; leave empty for the first page  |

## Details

This endpoint returns visible viewer comments, top replies, and thread metadata for anime or drama episodes on Bilibili. Requests require a numeric episode ID and accept optional parameters for sort order and pagination. It supplies user profile details, comment content, timestamps, and reaction counts for each entry.

### Use cases

- Analyze audience sentiment and reactions across individual anime episodes.
- Track the most liked viewer feedback by sorting comments by popularity.
- Archive discussion threads and timestamped user responses for historical research.
- Monitor viewer engagement trends across episodic releases over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/bangumi-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ep_id": 733316}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ep_id` | integer | Yes | Digits after ep in the episode URL |
| `mode` | integer | No | Sort: 3 hot, 2 time |
| `pagination_str` | string | No | Pagination JSON; leave empty for the first page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": {
    "assist": 0,
    "blacklist": 0,
    "callbacks": {},
    "config": {
      "read_only": false,
      "show_up_flag": true,
      "showtopic": 1
    },
    "control": {
      "answer_guide_android_url": "https://www.bilibili.com/h5/newbie/entry?navhide=1&re_src=6",
      "answer_guide_icon_url": "http://i0.hdslb.com/bfs/emote/96940d16602cacbbac796245b7bb99fa9b5c970c.png",
      "answer_guide_ios_url": "https://www.bilibili.com/h5/newbie/entry?navhide=1&re_src=12",
      "answer_guide_text": "需要升级成为lv2会员后才可以评论，先去答题转正吧！",
      "bg_text": "",
      "child_input_text": "尊重是评论打动人心的入场券",
      "disable_jump_emote": false,
      "empty_page": null,
      "enable_charged": false,
      "enable_cm_biz_helper": false,
      "giveup_input_text": "不发没关系，请继续友善哦~",
      "input_disable": false,
      "preload_resources": null,
      "root_input_text": "尊重是评论打动人心的入场券",
      "screenshot_icon_state": 2,
      "show_text": "",
      "show_type": 1,
      "upload_picture_icon_state": 2,
      "web_selection": false
    },
    "cursor": {
      "all_count": 43143,
      "is_begin": true,
      "is_end": false,
      "mode": 3,
      "mode_text": "",
      "name": "热门评论",
      "next": 0,
      "pagination_reply": {
        "next_offset": "CAESEDE4NDE1MDcxOTUyOTczOTEiAggB"
      },
      "prev": 0,
      "session_id": "1841507195297391",
      "support_mode": [
        2
      ]
    },
    "effects": {
      "preloading": ""
    },
    "note": 1,
    "replies": [
      {
        "action": 0,
        "assist": 0,
        "attr": 8589934592,
        "content": {
          "emote": {
            "[大哭]": "..."
          },
          "jump_url": {},
          "max_line": 6,
          "members": [],
          "message": "躺在我家狗身上看了两天，再别天南真的好哭，把狗毛都哭湿了一片[大哭][大哭]后悔这么晚入坑了[大哭][大哭]"
        },
        "count": 253,
        "ctime": 1763094453,
        "dialog": 0,
        "dialog_str": "0",
        "dynamic_id_str": "0",
        "fansgrade": 0,
        "folder": {
          "has_folded": false,
          "is_folded": false,
          "rule": ""
        },
        "invisible": false,
        "like": 7749,
        "member": {
          "avatar": "https://i2.hdslb.com/bfs/face/593bb8fd0bee378251bb307069588c1244e5eb68.jpg",
          "avatar_item": {
            "container_size": "...",
            "fallback_layers": "...",
            "mid": "607129742"
          },
          "contract_desc": "",
          "face_nft_new": 0,
          "fans_detail": null,
          "handle": "",
          "is_contractor": false,
          "is_senior_member": 0,
          "level_info": {
            "current_exp": 0,
            "current_level": 5,
            "current_min": 0,
            "next_exp": 0
          },
          "mid": "607129742",
          "nameplate": {
            "condition": "当前持有粉丝勋章最高等级>=10级",
            "image": "https://i2.hdslb.com/bfs/face/5a90f715451325c642a6ac39e01195cb6d075734.png",
            "image_small": "https://i2.hdslb.com/bfs/face/5bfc1b4fb3f4b411495dddb0b2127ad80f6fbcac.png",
            "level": "普通勋章",
            "name": "有爱楷模",
            "nid": 91
          },
          "nft_interaction": null,
          "official_verify": {
            "desc": "",
            "type": -1
          },
          "pendant": {
            "expire": 0,
            "image": "",
            "image_enhance": "",
            "image_enhance_frame": "",
            "n_pid": 0,
            "name": "",
            "pid": 0
          },
          "rank": "10000",
          "senior": {},
          "sex": "保密",
          "sign": "成分复杂꒰꒪꒫꒪⌯꒱",
          "tribee": null,
          "uname": "檀宁ovo"
        },
        "mid": 607129742,
        "mid_str": "607129742",
        "note_cvid_str": "0",
        "oid": 478818261,
        "oid_str": "478818261",
        "parent": 0
      }
    ],
    "top": {
      "admin": null,
      "upper": null,
      "vote": null
    },
    "top_replies": [],
    "upper": {
      "mid": 98627270
    },
    "vote": 0
  },
  "message": "OK",
  "ttl": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.cursor.all_count` | Total count of comments associated with the episode. |
| `data.cursor.is_end` | Boolean flag indicating whether the final page of comments has been reached. |
| `data.cursor.pagination_reply.next_offset` | String token used to request the subsequent page of comments. |
| `data.replies[].content.message` | Text content of the comment. |
| `data.replies[].ctime` | Unix timestamp indicating when the comment was submitted. |
| `data.replies[].like` | Total number of likes received by the comment. |
| `data.replies[].member.uname` | Display name of the user who posted the comment. |
| `data.replies[].rcount` | Number of direct sub-replies within the comment thread. |

### Notes

- Pass the numeric ep_id without the 'ep' prefix found in episode URLs.
- Set mode to 3 for sorting by popularity (hot) or 2 for chronological order (time).
- For pagination, provide pagination_str as a JSON string containing the exact next_offset value, and stop when is_end returns true.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/bangumi-comments.json`](../../../../catalog/models/bilibili/web/bangumi-comments.json) · Store page: https://www.sandbase.ai/model/bilibili/web/bangumi-comments
