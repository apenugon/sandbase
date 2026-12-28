# Hongguo Short Drama Post Comment Replies API: pricing, parameters and code examples

`hongguo/post-replies` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fpost-replies#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Fetch threaded replies under a specific comment on a Hongguo Short Drama post or fan-made video. Requires a comment ID and optionally accepts the post URL and type.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fpost-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fpost-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/post-replies", "comment_id": "7706904781206881049"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/post-replies', {'comment_id': '7706904781206881049'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/post-replies", {
  "comment_id": "7706904781206881049"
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
	result, err := c.Run(ctx, "hongguo/post-replies", sandbase.Params{
		"comment_id": "7706904781206881049",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/post-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Optional: the post or fan-made video the comment is on, written as for post_comments.  |
| `post_type` | string |  | post (a post, the default) or video (a fan-made video), as on post_comments.  |
| `comment_id` | string | yes | The comment whose replies you want: the id of a post_comments row.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 5 to 10 replies per page; under a fan-made video only the…  |

## Details

This endpoint retrieves replies posted under a specific Hongguo community comment, returning between 5 and 10 items per page. Requests require the comment identifier and can optionally include the parent content URL and content type. Pagination tokens allow stepping through subsequent pages of conversation threads.

### Use cases

- Track ongoing community conversations and discussions under specific Hongguo drama comments.
- Analyze user engagement and reaction patterns within comment threads.
- Identify influential commenters and monitor sub-replies for audience feedback.
- Archive nested responses under popular community discussion points.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/post-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "7706904781206881049", "url": "https://hongguoduanju.com/community/pugc/7696732123104824382"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | The comment whose replies you want: the id of a post_comments row. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 5 to 10 replies per page; under a fan-made video only the first page is shown. Each page is one call; the last page has no next_page_token. |
| `post_type` | string | No | post (a post, the default) or video (a fan-made video), as on post_comments. |
| `url` | string | No | Optional: the post or fan-made video the comment is on, written as for post_comments. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_replies",
  "count": 10,
  "next_page_token": "pt1.JDkIjlKgTawOmdeZdf8xLsm5AkDBt7GU-3-bj_LtqlssCFtXMuHs13Pbvb6rsXWyqH5XkTYXVFXuIKm3kG2oif7Lzk8nLlSkH1FyQzJpgRh_1kj_x8ntsQSOVNbbDZMH7voNJ2S2bnHxu-hyF1TF7e3tc...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "https://p3-novel.byteimg.com/img/novel-static/1437c63bc45b464bb1cc6cd6a7b0d4f1~tplv-1yzifmftcy-expand:200:0:0.png",
      "author_id": "3952120543061923",
      "author_name": "喜欢水金凤的那祖龙",
      "collected_at": "2026-12-27T08:40:30+00:00",
      "id": "7716607667518702361",
      "like_count": 0,
      "parent_id": "7706904781206881049",
      "platform": "hongguo",
      "post_id": "7696732123104824382",
      "posted_at": "2026-12-07T18:18:54+00:00",
      "rank": 1,
      "reply_count": 0,
      "text": ".....一"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name executed by this request. |
| `count` | The number of reply records returned in the current page. |
| `next_page_token` | The continuation token to supply in the page_token field for the next page of replies. |
| `pagination.has_more` | Indicates whether additional pages of replies exist. |
| `results[].id` | The unique identifier of the reply. |
| `results[].parent_id` | The identifier of the top-level comment that this reply belongs to. |
| `results[].text` | The text content of the reply. |
| `results[].author_name` | The screen name of the user who posted the reply. |
| `results[].like_count` | The total number of likes received by the reply. |
| `results[].posted_at` | The timestamp indicating when the reply was posted. |

### Notes

- Fan-made video comments only return the first page of replies.
- Each page yields between 5 and 10 replies; pass next_page_token as page_token to fetch subsequent items.
- Leave page_token empty on the initial request and keep all other parameters unchanged across paginated calls.
- The last page of replies does not return a next_page_token.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/post-replies.json`](../../../catalog/models/hongguo/post-replies.json) · Store page: https://www.sandbase.ai/model/hongguo/post-replies
