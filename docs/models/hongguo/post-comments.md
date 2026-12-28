# Hongguo Short Drama Post Comments API: pricing, parameters and code examples

`hongguo/post-comments` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fpost-comments#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List comments on a Hongguo Short Drama community post or fan-made video using its post ID or web link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fpost-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fpost-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/post-comments", "url": "7662762072404689470"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/post-comments', {'url': '7662762072404689470'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/post-comments", {
  "url": "7662762072404689470"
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
	result, err := c.Run(ctx, "hongguo/post-comments", sandbase.Params{
		"url": "7662762072404689470",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The community post or fan-made video: its ID (the id of a community_feed row) or a Hongguo community link, https://hongguoduanju.com/community/post/<ID> for a post or /community/pugc/<ID> for a video. Other forms are…  |
| `post_type` | string |  | post (a post, the default) or video (a fan-made video); a /community/pugc/ link counts as a video by itself.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. About 10 comments per page; on a fan-made video only the…  |

## Details

This API retrieves comments left on Hongguo community posts and fan-made videos, including comment text, metrics, and author profiles. It requires the item identifier or complete URL, with an optional flag to specify whether the item is a post or a video. Responses include pagination tokens to browse through subsequent comment pages.

### Use cases

- Analyze audience feedback and sentiment on short drama community discussions.
- Track comment volume and engagement metrics such as likes and view counts across user posts.
- Identify active community members and contributors from comment author profiles.
- Archive viewer reactions and feedback for fan-made drama videos.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "7662762072404689470"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The community post or fan-made video: its ID (the id of a community_feed row) or a Hongguo community link, https://hongguoduanju.com/community/post/<ID> for a post or /community/pugc/<ID> for a video. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. About 10 comments per page; on a fan-made video only the first dozen or so are shown. Each page is one call; the last page has no next_page_token. |
| `post_type` | string | No | post (a post, the default) or video (a fan-made video); a /community/pugc/ link counts as a video by itself. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_comments",
  "count": 5,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/tos-cn-i-1yzifmftcy/1d95c819d3ee411ebfd90ae545e8c457~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800902...",
      "author_id": "2350084853859402",
      "author_name": "斩女苏",
      "collected_at": "2026-12-27T08:40:30+00:00",
      "id": "7663494695143883545",
      "like_count": 5,
      "platform": "hongguo",
      "post_id": "7662762072404689470",
      "posted_at": "2026-07-17T15:42:22+00:00",
      "rank": 1,
      "reply_count": 0,
      "text": "螳螂看完了快出蓝星篇和宇宙篇",
      "view_count": 1430
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the comment. |
| `results[].post_id` | The identifier of the community post or video associated with the comment. |
| `results[].text` | The plain text content of the comment. |
| `results[].author_name` | The display name of the user who submitted the comment. |
| `results[].author_avatar_url` | The URL link to the comment author's profile picture. |
| `results[].like_count` | The total number of likes received by the comment. |
| `results[].reply_count` | The number of direct replies to the comment. |
| `results[].view_count` | The number of times the comment was viewed. |
| `results[].posted_at` | The timestamp indicating when the comment was posted. |
| `next_page_token` | The token used to fetch the next page of comments, which returns null on the final page. |

### Notes

- The url parameter accepts an item ID or a full link formatted as https://hongguoduanju.com/community/post/<ID> or /community/pugc/<ID>.
- Set post_type to video for fan-made videos, though links containing /community/pugc/ automatically apply this setting.
- Pages contain approximately 10 comments each, and fan-made videos only return roughly the first dozen comments.
- Pass next_page_token into page_token on subsequent calls to retrieve further results until next_page_token is null.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/post-comments.json`](../../../catalog/models/hongguo/post-comments.json) · Store page: https://www.sandbase.ai/model/hongguo/post-comments
