# Bilibili Game Review Replies API: pricing, parameters and code examples

`bilibili/game-comment-replies` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fgame-comment-replies#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List threaded replies to a specific game review on Bilibili using the game identifier and comment identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fgame-comment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fgame-comment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/game-comment-replies", "game_id": "111392", "comment_id": "CM2125778583694741504"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/game-comment-replies', {'game_id': '111392', 'comment_id': 'CM2125778583694741504'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/game-comment-replies", {
  "game_id": "111392",
  "comment_id": "CM2125778583694741504"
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
	result, err := c.Run(ctx, "bilibili/game-comment-replies", sandbase.Params{
		"game_id": "111392",
		"comment_id": "CM2125778583694741504",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/game-comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | The sort of the game_reviews call where you found the review: default, helpful or latest; default when left out. With a different sort the review is not found.  |
| `game_id` | string | yes | The game the review belongs to: its numeric ID or the link to its detail page, the same game_id you passed to game_reviews. A value without a recognizable game ID returns 422.  |
| `comment_id` | string | yes | The review's ID, the id of a game_reviews row, such as CM2125778583694741504. Any other form returns 422.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 10 replies per page; each page is one call. A reply…  |
| `comment_page` | integer |  | For game_comment_replies: the page number of the game_reviews call where you found the review, an integer from 1 to 100000; 1 if left out. The review is looked up on that page and the pages next to it. When it has…  |

## Details

This API retrieves user replies posted under a specific game review on Bilibili. Requests require the numeric game ID or store link, the target review comment ID, and the review page context. It returns paginated reply threads along with status tokens for subsequent requests.

### Use cases

- Read user responses to specific critiques of a video game.
- Monitor community discussions under top-rated game reviews.
- Track community feedback and arguments within game review comment threads.
- Extract threaded conversations to evaluate player sentiment regarding specific gameplay features.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/game-comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"game_id": "111392", "comment_id": "CM2125778583694741504"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `game_id` | string | Yes | The game the review belongs to: its numeric ID or the link to its detail page, the same game_id you passed to game_reviews. A value without a recognizable game ID returns 422. |
| `comment_id` | string | Yes | The review's ID, the id of a game_reviews row, such as CM2125778583694741504. Any other form returns 422. |
| `comment_page` | integer | No | For game_comment_replies: the page number of the game_reviews call where you found the review, an integer from 1 to 100000; 1 if left out. The review is looked up on that page and the pages next to it. When it has moved to another page, the result is empty with empty_reason review_moved: call game_reviews again and pass the page it is on now. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 10 replies per page; each page is one call. A reply posted or deleted while you page can make a row repeat, so drop duplicates by id. Tokens last 24 hours, and the last page has no next_page_token. |
| `sort` | string | No | The sort of the game_reviews call where you found the review: default, helpful or latest; default when left out. With a different sort the review is not found. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "game_comment_replies",
  "count": 0,
  "empty_reason": {
    "code": "review_moved",
    "message": "This review was not found on or next to the comment_page you gave; reviews move to later pages as new ones are posted. Call game_reviews again with the same ..."
  },
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "bilibili",
  "refund": {
    "credits": 57,
    "status": "succeeded"
  },
  "results": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific API action executed. |
| `count` | Number of reply items returned in the current response. |
| `empty_reason.code` | Error code explaining why no replies were retrieved. |
| `empty_reason.message` | Explanation of why the review or its replies could not be found. |
| `next_page_token` | Token used to request the next page of replies, or null if on the final page. |
| `pagination.has_more` | Indicates whether additional pages of replies exist. |
| `pagination.page` | Current page index of the reply list. |
| `pagination.stop_reason` | Reason indicating why reply pagination ended. |
| `results` | List of reply objects associated with the target review. |

### Notes

- Provide game_id as a numeric ID or detail URL, and comment_id matching the review ID.
- If reviews shift positions because newer reviews appear, the response returns empty with empty_reason.code set to review_moved.
- Each page yields up to 10 replies via page_token, which expires after 24 hours.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/game-comment-replies.json`](../../../catalog/models/bilibili/game-comment-replies.json) · Store page: https://www.sandbase.ai/model/bilibili/game-comment-replies
