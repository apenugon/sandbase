# Bilibili Dynamic Comments API: pricing, parameters and code examples

`bilibili/web/dynamic-comments` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fdynamic-comments#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieves comments and discussion threads from Bilibili image and text dynamic posts. Requires either a dynamic post ID or a comment-section target ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fdynamic-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fdynamic-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/dynamic-comments", "oid": "117790535126639", "comment_type": 1}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/dynamic-comments', {'oid': '117790535126639', 'comment_type': 1})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/dynamic-comments", {
  "oid": "117790535126639",
  "comment_type": 1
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
	result, err := c.Run(ctx, "bilibili/web/dynamic-comments", sandbase.Params{
		"oid": "117790535126639",
		"comment_type": 1,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/dynamic-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `oid` | string |  | Comment-section ID; provide either oid or dynamic_id  |
| `mode` | integer |  | Sort: 3 hot, 2 time  |
| `dynamic_id` | string |  | Dynamic ID; provide either dynamic_id or oid  |
| `comment_type` | integer |  | Only with oid; defaults to 11 (image posts)  |
| `pagination_str` | string |  | Pagination JSON; leave empty for the first page  |

## Details

Fetch comments, replies, and pinned threads for image or text dynamics on Bilibili. Requests require either a dynamic ID or a target comment section ID (oid) with its corresponding comment type. Output includes comment content, author details, like counts, and pagination cursor tokens.

### Use cases

- Analyze audience feedback and sentiment on Bilibili creator text posts.
- Monitor user interactions and like counts across image dynamic updates.
- Extract top-rated community discussions for audience trend reporting.
- Archive dynamic comment threads for community moderation records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/dynamic-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"oid": "117790535126639", "comment_type": 1}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dynamic_id` | string | No | Dynamic ID; provide either dynamic_id or oid |
| `oid` | string | No | Comment-section ID; provide either oid or dynamic_id |
| `comment_type` | integer | No | Only with oid; defaults to 11 (image posts) |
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
      "child_input_text": "轻轻敲醒沉睡的心灵，让我看看你的点评",
      "disable_jump_emote": false,
      "empty_page": null,
      "enable_charged": false,
      "enable_cm_biz_helper": false,
      "giveup_input_text": "不发没关系，请继续友善哦~",
      "input_disable": false,
      "preload_resources": null,
      "root_input_text": "轻轻敲醒沉睡的心灵，让我看看你的点评",
      "screenshot_icon_state": 1,
      "show_text": "",
      "show_type": 1,
      "upload_picture_icon_state": 1,
      "web_selection": false
    },
    "cursor": {
      "all_count": 1975,
      "is_begin": true,
      "is_end": false,
      "mode": 3,
      "mode_text": "",
      "name": "热门评论",
      "next": 0,
      "pagination_reply": {
        "next_offset": "CAESEDE4NDE1MDc3NzE5MTczMzYiAggB"
      },
      "prev": 0,
      "session_id": "1841507771917336",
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
        "attr": 134217728,
        "content": {
          "emote": {
            "[doge]": "..."
          },
          "jump_url": {},
          "max_line": 6,
          "members": [],
          "message": "[doge]",
          "picture_scale": 1.2,
          "pictures": [
            "..."
          ]
        },
        "count": 15,
        "ctime": 1797420691,
        "dialog": 0,
        "dialog_str": "0",
        "dynamic_id": 1282401179331985414,
        "dynamic_id_str": "1282401179331985414",
        "fansgrade": 0,
        "folder": {
          "has_folded": false,
          "is_folded": false,
          "rule": ""
        },
        "invisible": false,
        "like": 53,
        "member": {
          "avatar": "https://i2.hdslb.com/bfs/face/70e9f15344e6521faefc14305ff9293f4c3c9a67.jpg",
          "avatar_item": {
            "container_size": "...",
            "fallback_layers": "...",
            "mid": "3546569896888586"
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
          "mid": "3546569896888586",
          "nameplate": {
            "condition": "",
            "image": "",
            "image_small": "",
            "level": "",
            "name": "",
            "nid": 0
          },
          "nft_interaction": null,
          "official_verify": {
            "desc": "",
            "type": -1
          },
          "pendant": {
            "expire": 0,
            "image": "https://i2.hdslb.com/bfs/garb/item/0688b6bcc9e5e96a19a2b91594774e71b0cf9d2a.png",
            "image_enhance": "https://i2.hdslb.com/bfs/garb/item/0688b6bcc9e5e96a19a2b91594774e71b0cf9d2a.png",
            "image_enhance_frame": "",
            "n_pid": 1887,
            "name": "公主连结佩可莉姆",
            "pid": 1887
          },
          "rank": "10000",
          "senior": {},
          "sex": "男",
          "sign": "",
          "tribee": null,
          "uname": "用户205675860"
        },
        "mid": 3546569896888586,
        "mid_str": "3546569896888586",
        "note_cvid_str": "0",
        "oid": 117790535126639,
        "oid_str": "117790535126639"
      }
    ],
    "top": {
      "admin": null,
      "upper": null,
      "vote": null
    },
    "top_replies": [],
    "upper": {
      "mid": 2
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
| `code` | Response status code, where 0 indicates success. |
| `data.cursor.all_count` | Total number of comments associated with the post. |
| `data.cursor.is_end` | Boolean indicating whether the final page of comments has been reached. |
| `data.cursor.pagination_reply.next_offset` | Pagination token required to retrieve the subsequent page of comments. |
| `data.replies[].content.message` | Plain text content of the dynamic comment. |
| `data.replies[].like` | Total count of likes received by the comment. |
| `data.replies[].ctime` | Unix timestamp indicating when the comment was submitted. |
| `data.replies[].member.uname` | Display username of the comment author. |
| `data.replies[].member.mid` | Unique user ID of the comment author. |

### Notes

- Provide exactly one target identifier: either dynamic_id or oid.
- When providing oid, set comment_type to 11 for image posts or 17 for text posts; comment_type must be omitted when dynamic_id is used.
- To paginate, pass the string from data.cursor.pagination_reply.next_offset into pagination_str as {"offset":"<next_offset>"} until is_end is true.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/dynamic-comments.json`](../../../../catalog/models/bilibili/web/dynamic-comments.json) · Store page: https://www.sandbase.ai/model/bilibili/web/dynamic-comments
