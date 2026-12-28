# Bilibili Game Comment Replies API: pricing, parameters and code examples

`bilibili/web/game-comment-replies` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fgame-comment-replies#inspect)

**Price:** $0.001 per call · **Modes:** sync

List replies to a specific game comment on Bilibili using the game identifier and parent comment number.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-comment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fgame-comment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/game-comment-replies", "game_base_id": 103496, "comment_no": "CM2102989541098000384"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/game-comment-replies', {'game_base_id': 103496, 'comment_no': 'CM2102989541098000384'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/game-comment-replies", {
  "game_base_id": 103496,
  "comment_no": "CM2102989541098000384"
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
	result, err := c.Run(ctx, "bilibili/web/game-comment-replies", sandbase.Params{
		"game_base_id": 103496,
		"comment_no": "CM2102989541098000384",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/game-comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_num` | integer |  | One-based page number  |
| `page_size` | integer |  | Items per page  |
| `comment_no` | string | yes | Parent comment number from the game comments endpoint  |
| `game_base_id` | integer | yes | Game ID from the detail URL  |

## Details

This endpoint returns paginated replies attached to a specific game comment on Bilibili. Queries require the numeric game base ID and the parent comment string identifier. Each record provides reply text, author profile metadata, recipient details, and upvote statistics.

### Use cases

- Extract community discussions nested under specific game reviews.
- Monitor user feedback directed toward official developer responses.
- Archive comment threads for gaming sentiment research.
- Track upvote counts and engagement metrics on specific replies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/game-comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"game_base_id": 103496, "comment_no": "CM2102989541098000384"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `game_base_id` | integer | Yes | Game ID from the detail URL |
| `comment_no` | string | Yes | Parent comment number from the game comments endpoint |
| `page_num` | integer | No | One-based page number |
| `page_size` | integer | No | Items per page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": {
    "list": [
      {
        "comment_no": "CM2102989541098000384",
        "content": "99+人呢？",
        "emotes": {},
        "evaluate_status": 0,
        "is_official_reply": false,
        "jump_urls": {},
        "publish_time": "2026-09-25 12:34:55",
        "reply_no": "RP2103342460406206464",
        "reply_type": 1,
        "report_status": 0,
        "uid": 3546896700278949,
        "up_count": 0,
        "user_face": "//i0.hdslb.com/bfs/face/a77374135df53381d1cc27bb07b05b9037cb8beb.jpg",
        "user_level": 3,
        "user_name": "地瓜五块二",
        "user_official_verify_desc": "",
        "user_official_verify_type": -1
      }
    ],
    "page_count": 3,
    "page_number": 1,
    "page_size": 10
  },
  "message": "成功",
  "request_id": "DtxBwAYZGMnVeIivUTIcHSyF4pFSG5zs",
  "ts": 1798346878628
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.list[]` | List of reply entries associated with the parent comment. |
| `data.list[].comment_no` | Identifier of the parent comment. |
| `data.list[].reply_no` | Unique identifier for the reply entry, suitable for deduplication. |
| `data.list[].content` | Text content of the reply. |
| `data.list[].user_name` | Username of the author who left the reply. |
| `data.list[].uid` | Numeric user identifier of the reply author. |
| `data.list[].up_count` | Number of upvotes received by the reply. |
| `data.list[].to_user_name` | Username of the recipient when replying directly to another user. |
| `data.page_number` | Current page index of the result set. |
| `data.page_count` | Total number of available pages. |

### Notes

- Requests require both game_base_id and comment_no matching an existing game comment thread.
- Pagination is configured using page_num and page_size, while results report page_number and page_count.
- Empty pages may omit the page_count field.
- The reply_no field provides a unique string for deduplication across pages.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/game-comment-replies.json`](../../../../catalog/models/bilibili/web/game-comment-replies.json) · Store page: https://www.sandbase.ai/model/bilibili/web/game-comment-replies
