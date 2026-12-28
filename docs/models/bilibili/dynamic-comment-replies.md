# Bilibili Post Comment Replies API: pricing, parameters and code examples

`bilibili/dynamic-comment-replies` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fdynamic-comment-replies#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List replies to a specific top-level comment on a Bilibili dynamic post using the post identifier and comment ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fdynamic-comment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fdynamic-comment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/dynamic-comment-replies", "url": "https://t.bilibili.com/1277450782865621011", "comment_id": "322086901329"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/dynamic-comment-replies', {'url': 'https://t.bilibili.com/1277450782865621011', 'comment_id': '322086901329'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/dynamic-comment-replies", {
  "url": "https://t.bilibili.com/1277450782865621011",
  "comment_id": "322086901329"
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
	result, err := c.Run(ctx, "bilibili/dynamic-comment-replies", sandbase.Params{
		"url": "https://t.bilibili.com/1277450782865621011",
		"comment_id": "322086901329",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/dynamic-comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The dynamic the comment is on: its numeric ID or a dynamic link, in the same forms as dynamic_detail.  |
| `comment_id` | string | yes | The top-level comment's numeric ID, the id of a dynamic_comments row. A comment or dynamic that does not exist returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 20 replies per page, up to about 5,000 in all; each…  |

## Details

This endpoint returns replies made under a top-level comment on a Bilibili dynamic post. It requires the post URL or numeric ID and the target comment ID. Results provide reply text, author profiles, timestamps, and engagement counts.

### Use cases

- Track conversation threads responding to specific feedback on a dynamic post.
- Analyze sentiment and discussion depth across nested comment threads.
- Monitor interactions from verified accounts or the original uploader within comment replies.
- Archive sub-thread discussion data for community oversight and research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/dynamic-comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://t.bilibili.com/1277450782865621011", "comment_id": "322086901329"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The dynamic the comment is on: its numeric ID or a dynamic link, in the same forms as dynamic_detail. |
| `comment_id` | string | Yes | The top-level comment's numeric ID, the id of a dynamic_comments row. A comment or dynamic that does not exist returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 20 replies per page, up to about 5,000 in all; each page is one call. Tokens last 24 hours. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "dynamic_comment_replies",
  "count": 2,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "bilibili",
  "results": [
    {
      "author_avatar_url": "https://i0.hdslb.com/bfs/face/b050d8680cb9e58dbe57f44ba67746f8020f7624.jpg",
      "author_id": "3546918032509752",
      "author_is_verified": false,
      "author_level": 4,
      "author_name": "共鸣解放",
      "author_url": "https://space.bilibili.com/3546918032509752",
      "id": "322087107905",
      "ip_location": "江西",
      "is_by_uploader": false,
      "is_liked_by_uploader": false,
      "is_pinned": false,
      "like_count": 3,
      "platform": "bilibili",
      "posted_at": "2026-12-03T13:19:37+00:00",
      "reply_count": 0,
      "root_comment_id": "322086901329",
      "root_reply_count": 2,
      "text": "3. 时代身份+史实佐证，推导人物经历与转变\n角色的身份指向维多利亚时代宴会厅里的当红舞女。结合维多利亚时代的真实历史背景，我们可以推想她的所见所闻，解释她如今疯狂、享受于杀戮起舞的状态。\n维多利亚时代的剧院、音乐厅舞女，处在非常尴尬的夹缝位置：\n- 社会偏见根深蒂固：当时主流观念认为，女性在舞台公开展示身姿是不...",
      "url": "https://t.bilibili.com/1277450782865621011#reply322087107905"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of replies returned in the current response page. |
| `next_page_token` | Token used to retrieve the subsequent page of replies, or null if no further pages exist. |
| `results[].id` | Numeric identifier of the specific reply. |
| `results[].root_comment_id` | Numeric identifier of the parent top-level comment. |
| `results[].author_name` | Display name of the user who posted the reply. |
| `results[].author_id` | Numeric user ID of the reply author. |
| `results[].text` | Plain text content of the reply. |
| `results[].like_count` | Number of likes the reply has accumulated. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the reply was posted. |
| `results[].ip_location` | Geographic location of the user based on their IP address. |

### Notes

- Accepts the dynamic post as either a full URL or a numeric post ID along with the numeric top-level comment ID.
- Returns up to 20 replies per page and up to roughly 5,000 replies in total per comment thread.
- Pagination relies on passing back the next_page_token from the prior response, with tokens valid for 24 hours.
- Requests targeting an invalid or nonexistent post ID or comment ID yield an empty results array.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/dynamic-comment-replies.json`](../../../catalog/models/bilibili/dynamic-comment-replies.json) · Store page: https://www.sandbase.ai/model/bilibili/dynamic-comment-replies
