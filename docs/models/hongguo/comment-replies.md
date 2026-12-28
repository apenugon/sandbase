# Hongguo Short Drama Comment Replies API: pricing, parameters and code examples

`hongguo/comment-replies` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fcomment-replies#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List replies under a Hongguo series review or episode comment using its comment ID. Returns up to 20 replies per page with text, author profiles, and engagement metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcomment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fcomment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/comment-replies", "comment_id": "7713759679256462142"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/comment-replies', {'comment_id': '7713759679256462142'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/comment-replies", {
  "comment_id": "7713759679256462142"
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
	result, err := c.Run(ctx, "hongguo/comment-replies", sandbase.Params{
		"comment_id": "7713759679256462142",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `comment_id` | string | yes | The comment to read replies under: the id of a series_reviews or episode_comments row.  |
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |
| `comment_type` | string |  | What kind of comment comment_id is: review (a series review, the default) or episode_comment (a comment on one episode).  |

## Details

This endpoint returns a flat list of replies associated with a specific series review or episode comment on Hongguo. It requires a comment identifier and optionally accepts a comment type to differentiate reviews from episode comments. Each response includes the reply text, author details, like counts, and pagination tokens.

### Use cases

- Retrieve discussion threads beneath popular series reviews.
- Monitor user debates and reactions to specific drama episodes.
- Evaluate audience sentiment regarding ongoing story plots and character arcs.
- Extract engagement metrics like counts on community feedback.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "7713759679256462142"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | The comment to read replies under: the id of a series_reviews or episode_comments row. |
| `comment_type` | string | No | What kind of comment comment_id is: review (a series review, the default) or episode_comment (a comment on one episode). |
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_replies",
  "count": 20,
  "next_page_token": "pt1.5so0izX98iVAukH3VSIKk2PikZ2zFjRwMCB6_xRKGIrYZA9RlG5IAaefpmm8MFO0lzd9uFt2SEIuwZ83Z823N_QgbREIX1BK3pLtNPtJJ62xgUfCUH67UoIco5NgUZpVclKLExH_qa2GyB-My9DQpNOwT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "https://p3-novel.byteimg.com/img/novel-static/1437c63bc45b464bb1cc6cd6a7b0d4f1~tplv-1yzifmftcy-expand:200:0:0.png",
      "author_name": "魔改纯爱苟都不看",
      "collected_at": "2026-12-27T08:40:12+00:00",
      "comment_id": "7713759679256462142",
      "id": "7716191424854344473",
      "like_count": 12,
      "parent_id": "7713759679256462142",
      "platform": "hongguo",
      "posted_at": "2026-12-06T15:12:57+00:00",
      "rank": 1,
      "reply_count": 0,
      "text": "后续别魔改，一定要是后宫啊"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the reply. |
| `results[].comment_id` | Identifier of the top-level review or episode comment holding this thread. |
| `results[].parent_id` | Identifier of the immediate comment or reply that this item responds to. |
| `results[].text` | Body text of the reply. |
| `results[].author_name` | Display name of the user who posted the reply. |
| `results[].author_avatar_url` | URL link to the author profile photo. |
| `results[].like_count` | Number of likes received on the reply. |
| `results[].posted_at` | Timestamp indicating when the reply appeared on the platform. |
| `next_page_token` | Opaque string token to pass as page_token to fetch the next page of replies. |
| `pagination.has_more` | Boolean flag indicating whether more pages of replies are available. |

### Notes

- Set comment_type to review for series reviews or episode_comment for episode comments.
- All reply levels are returned together in a single flat list.
- For pagination, pass next_page_token as the page_token in the next request with all other parameters unchanged.
- Providing a comment_id that does not exist returns an empty results array.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/comment-replies.json`](../../../catalog/models/hongguo/comment-replies.json) · Store page: https://www.sandbase.ai/model/hongguo/comment-replies
