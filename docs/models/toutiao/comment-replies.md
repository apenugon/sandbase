# Toutiao Comment Replies API: pricing, parameters and code examples

`toutiao/comment-replies` · data API · Toutiao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/toutiao.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=toutiao%2Fcomment-replies#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List nested replies under a specific top-level Toutiao comment using its comment ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fcomment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fcomment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "toutiao/comment-replies", "comment_id": "7713421738310550306"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('toutiao/comment-replies', {'comment_id': '7713421738310550306'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("toutiao/comment-replies", {
  "comment_id": "7713421738310550306"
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
	result, err := c.Run(ctx, "toutiao/comment-replies", sandbase.Params{
		"comment_id": "7713421738310550306",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/toutiao/comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `comment_id` | string | yes | The ID of a top-level Toutiao comment, the id of a comments row (digits only).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Keep comment_id the same; 20 replies per page. Each page is…  |

## Details

Retrieves thread replies for a designated top-level Toutiao comment, returning up to 20 results per page. Requires a numeric comment ID and accepts a pagination token for retrieving later pages.

### Use cases

- Track conversation threads and secondary discussions under specific top-level comments.
- Analyze audience sentiment and engagement patterns across extended discussion chains.
- Identify high-engagement replies and direct interactions from original post creators.
- Audit user interactions and geographic source locations within comment threads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/toutiao/comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "7713421738310550306"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | The ID of a top-level Toutiao comment, the id of a comments row (digits only). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Keep comment_id the same; 20 replies per page. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_replies",
  "count": 6,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "toutiao",
  "results": [
    {
      "author_avatar_url": "https://p3-sign.toutiaoimg.com/user-avatar/88dfacec73c1393acf9fbff49aabeac9~300x300.image?_iz=112761&from=tt_user.comment&lk3s=a67912db&x-expires=1799020800&...",
      "author_id": "88231061374",
      "author_name": "188的小矮子",
      "author_url": "https://www.toutiao.com/c/user/88231061374/",
      "author_verified": false,
      "collected_at": "2026-12-27T14:57:32+00:00",
      "comment_reply_count": 6,
      "dislike_count": 0,
      "id": "7713502667184112424",
      "ip_location": "河南",
      "is_creator": false,
      "is_hearted": false,
      "is_pinned": false,
      "like_count": 5,
      "parent_id": "7713421738310550306",
      "platform": "toutiao",
      "post_id": "7713225589464777245",
      "posted_at": "2026-11-29T08:09:57+00:00",
      "rank": 1,
      "reply_to_id": "7713421738310550306",
      "root_id": "7713421738310550306",
      "text": "哪有这么便宜？"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of replies returned in the current response page. |
| `next_page_token` | Token used to fetch the next page of replies, or null when reaching the end of the list. |
| `results[].id` | Unique identifier of the reply. |
| `results[].text` | Text body of the reply. |
| `results[].author_name` | Display name of the user who posted the reply. |
| `results[].like_count` | Number of likes received on the reply. |
| `results[].parent_id` | Identifier of the top-level parent comment hosting this reply. |
| `results[].reply_to_id` | Identifier of the specific comment or reply this item answers. |
| `results[].is_creator` | Indicates whether the reply author is the creator of the post. |

### Notes

- The comment_id parameter must be a string containing digits only.
- Each page returns up to 20 replies.
- For pagination, pass next_page_token into page_token in the next request while keeping comment_id unchanged.
- The last page returns null for next_page_token and false for pagination.has_more.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/toutiao/comment-replies.json`](../../../catalog/models/toutiao/comment-replies.json) · Store page: https://www.sandbase.ai/model/toutiao/comment-replies
