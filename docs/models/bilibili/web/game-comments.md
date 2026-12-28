# Bilibili Game Comments API: pricing, parameters and code examples

`bilibili/web/game-comments` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-comments#inspect)

**Price:** $0.001 per call · **Modes:** sync

List user reviews, ratings, and discussion threads for a specified Bilibili game ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-comments", "game_base_id": 103496}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-comments', {'game_base_id': 103496})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-comments", {
  "game_base_id": 103496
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
	result, err := c.Run(ctx, "bilibili/web/game-comments", sandbase.Params{
		"game_base_id": 103496,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/game-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_num` | integer |  | One-based page number  |
| `page_size` | integer |  | Comments per page  |
| `game_base_id` | integer | yes | Game ID from the detail URL  |

## Details

Retrieve paginated game reviews, user ratings, and nested replies from Bilibili. The endpoint requires a game base identifier, along with optional controls for page number and page size. The response list is empty when querying past the final page or when a title has no reviews.

### Use cases

- Analyze player sentiment and feedback trends for specific mobile or PC titles.
- Track user ratings alongside recorded gameplay duration over time.
- Collect community discussions and nested user responses for game research.
- Feed a review aggregator dashboard displaying top comments and upvote counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"game_base_id": 103496, "page_size": 5}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `game_base_id` | integer | Yes | Game ID from the detail URL |
| `page_num` | integer | No | One-based page number |
| `page_size` | integer | No | Comments per page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": {
    "current_type_total": 576837,
    "is_bgc_game": false,
    "list": [
      {
        "comment_no": "CM2102989541098000384",
        "content": "看到好多人都在写日记呀，我也想写一写[原神_哇]\n本人是一个60级已经有两个小萌新的佬萌新[原神_欸嘿]喜欢:芙宁娜(推) 蓝砚 千织 伊斯塔露(总结喜欢小女孩[原神_欸嘿]) \nUID:533840857有需要可以加，都会同意的[原神_喝茶]但是工作日和版本更新后几天或者说快要下线了的时候世界不放人进，还请多多...",
        "device_type": "",
        "down_count": 13,
        "emotes": {
          "[原神_哇]": {
            "size": 1,
            "text": "[原神_哇]",
            "url": "https://i0.hdslb.com/bfs/emote/8188ddf95bace929d382c7a83214afde79d83bfc.png"
          },
          "[原神_哼]": {
            "size": 1,
            "text": "[原神_哼]",
            "url": "https://i0.hdslb.com/bfs/emote/91ed33b74bc36873c3ac8b2648f70d7ab6d8ab78.png"
          },
          "[原神_喝茶]": {
            "size": 1,
            "text": "[原神_喝茶]",
            "url": "https://i0.hdslb.com/bfs/emote/1de5789fbb3526ef7823c54db7081790a38e7044.png"
          },
          "[原神_嗯]": {
            "size": 1,
            "text": "[原神_嗯]",
            "url": "https://i0.hdslb.com/bfs/emote/8b0a87e414f453a29730b6e0f45ca61f2f898688.png"
          },
          "[原神_欸嘿]": {
            "size": 1,
            "text": "[原神_欸嘿]",
            "url": "https://i0.hdslb.com/bfs/emote/8fba438fcbe0550877b04efd768d857082307c5e.png"
          },
          "[原神_生气]": {
            "size": 1,
            "text": "[原神_生气]",
            "url": "https://i0.hdslb.com/bfs/emote/90a38c34742899f8e84138ed55f56cad3ba611fb.png"
          },
          "[原神表情包_纠结]": {
            "size": 2,
            "text": "[原神表情包_纠结]",
            "url": "https://i0.hdslb.com/bfs/garb/4334ef5c8b3f7de27b88483b3c93d2f7818ce96c.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_不要]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_不要]",
            "url": "https://i0.hdslb.com/bfs/garb/ca1320c939bc34cc380711eccb38036cfd37c7fd.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_嘻嘻]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_嘻嘻]",
            "url": "https://i0.hdslb.com/bfs/garb/b7e5b01587d87dbafcf6911a9b94e22d9599dab5.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_大哭]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_大哭]",
            "url": "https://i0.hdslb.com/bfs/garb/e16dc0c1272a6a6659f963a973f6117ab75510f1.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_忧伤]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_忧伤]",
            "url": "https://i0.hdslb.com/bfs/garb/9cb2e0c2c0e2d3f742a4e8159fd2e3fc8a5b1248.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_思考]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_思考]",
            "url": "https://i0.hdslb.com/bfs/garb/74d6ed01319acfc642e6e7bdad9118594ee98ffe.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_感动]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_感动]",
            "url": "https://i0.hdslb.com/bfs/garb/c040aca8e5c46eb10cdbcc90a8e25208487ffa90.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_拥抱]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_拥抱]",
            "url": "https://i0.hdslb.com/bfs/garb/e89488737cbdfd7f01157d5d63b31eba9ba37f4f.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_求求]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_求求]",
            "url": "https://i0.hdslb.com/bfs/garb/033d28b7710cb85fefcd300b25ee6f4f9bb284d8.png"
          },
          "[洛天依14周年·纯蓝幻乐 静态表情包_送花]": {
            "size": 2,
            "text": "[洛天依14周年·纯蓝幻乐 静态表情包_送花]",
            "url": "https://i0.hdslb.com/bfs/garb/b27d5be46236cd9f2bdcca16dac6ff6a117f67ca.png"
          }
        },
        "evaluate_status": 0,
        "game_base_id": 103496,
        "grade": 10,
        "hot_recall": false,
        "jump_urls": {},
        "mark_hot_list": [],
        "play_duration": 387,
        "play_duration_text": "游戏时长387天",
        "publish_time": "2026-12-27 09:18:57",
        "rating_only": 0,
        "reply_count": 27,
        "reply_list": [
          {
            "comment_no": "CM2102989541098000384",
            "content": "写的好长呀，在这里蹲一下吧，等待一下明天的[蹲蹲]",
            "emotes": {
              "[蹲蹲]": {
                "size": 1,
                "text": "[蹲蹲]",
                "url": "https://i0.hdslb.com/bfs/emote/878f1dfac79622050f730d1fee5f7b1a55951c74.png"
              }
            },
            "evaluate_status": 0,
            "is_official_reply": false,
            "jump_urls": {},
            "publish_time": "2026-11-04 23:51:34",
            "reply_no": "RP2118008259372781568",
            "reply_type": 1,
            "report_status": 0,
            "uid": 3546786260060513,
            "up_count": 3,
            "user_face": "//i2.hdslb.com/bfs/face/95226aea1c4aefa2c58f848d7326944b5cd604a8.jpg",
            "user_level": 2,
            "user_name": "洪璋",
            "user_official_verify_desc": "",
            "user_official_verify_type": -1
          }
        ],
        "report_status": 0,
        "uid": 3546793275034568,
        "up_count": 157,
        "user_face": "//i2.hdslb.com/bfs/face/c515d4e9ed98f9663fea3e9bb68895289df9e3ea.jpg",
        "user_level": 4,
        "user_name": "偷藏tt",
        "user_official_verify_desc": "",
        "user_official_verify_type": -1
      }
    ],
    "only_score_total": 0,
    "page_count": 115368,
    "page_number": 1,
    "page_size": 5,
    "show_only_score": false
  },
  "message": "成功",
  "request_id": "4ERLF6wRRhWKgx4a6wGF0ZzXJz9jBkim",
  "ts": 1798346876084
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.current_type_total` | Total count of comments available for the game. |
| `data.list[].comment_no` | Unique string identifier for the comment. |
| `data.list[].content` | Text body of the comment. |
| `data.list[].grade` | Numerical rating score assigned by the user. |
| `data.list[].play_duration` | Recorded gameplay duration in days. |
| `data.list[].up_count` | Number of upvotes received by the comment. |
| `data.list[].down_count` | Number of downvotes received by the comment. |
| `data.list[].reply_count` | Total number of replies attached to the comment. |
| `data.list[].user_name` | Display username of the commenter. |
| `data.list[].reply_list[].content` | Text body of an individual reply. |

### Notes

- Pagination starts at 1 for page_num.
- The list array returns empty past the last page or when a game has no feedback.
- Use comment_no to handle deduplication across paginated requests.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-comments.json`](../../../../catalog/models/bilibili/web/game-comments.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-comments
