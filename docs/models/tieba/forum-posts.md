# Baidu Tieba Forum Posts API: pricing, parameters and code examples

`tieba/forum-posts` · data API · Baidu Tieba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu-tieba.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tieba%2Fforum-posts#inspect)

**Price:** $0.063063 per run in this example (actual price may vary) · **Modes:** sync

List posts from a specific Baidu Tieba forum sorted by latest reply, newest thread, or featured status.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.063063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.063063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tieba%2Fforum-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tieba%2Fforum-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tieba/forum-posts", "forum": "图拉丁"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tieba/forum-posts', {'forum': '图拉丁'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tieba/forum-posts", {
  "forum": "图拉丁"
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
	result, err := c.Run(ctx, "tieba/forum-posts", sandbase.Params{
		"forum": "图拉丁",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tieba/forum-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `forum` | string | yes | Only posts in this forum, by its name in Chinese without the final character for bar. Leave it out for all forums.  |
| `list_type` | string |  | Which posts: latest_reply (default), newest or featured (picked by the forum's moderators).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns thread details from a Baidu Tieba forum, including post titles, text excerpts, engagement metrics, and attached image URLs. It requires the target forum name in Chinese and optionally accepts sorting criteria such as latest reply, newest, or moderator-featured items. Each call returns around 30 results alongside a pagination cursor.

### Use cases

- Track active consumer discussions and user questions within niche interest communities.
- Monitor moderator-featured threads to identify prominent topics across specific forums.
- Extract post excerpts and images to analyze community sentiment and trending keywords.
- Measure thread engagement by tracking reply counts and like counts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tieba/forum-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"forum": "图拉丁"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `forum` | string | Yes | Only posts in this forum, by its name in Chinese without the final character for bar. Leave it out for all forums. |
| `list_type` | string | No | Which posts: latest_reply (default), newest or featured (picked by the forum's moderators). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "forum_posts",
  "count": 30,
  "next_page_token": "pt1.BT8zymrE6oQcsjdQtZUqyO6vUB_3yCgbY-vVOddqb3nfvgBePHTK9YoghaEdw70ZPFy2R42gT-X8Lle99IIjMbHJJF-BpkpJVhVd3UTnACuwNu41CbO-kLVlHYsVVzfYREw2_BbOOWD2hYdpJinuRtddM...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "tieba",
  "results": [
    {
      "author_id": "2617429695",
      "author_name": "shyp15😷",
      "collected_at": "2026-12-27T16:45:37+08:00",
      "forum_name": "图拉丁",
      "image_urls": [],
      "is_pinned": true,
      "last_reply_at": "2026-12-27T16:26:49+08:00",
      "like_count": 8519,
      "platform": "tieba",
      "post_id": "10707741591",
      "posted_at": "2026-05-11T20:01:08+08:00",
      "rank": 1,
      "reply_count": 30363,
      "text": "图拉丁吧硬件公共互换平台、方便吧友互通有无，单开删封。",
      "title": "【农贸】图拉丁吧硬件交流平台友好互换",
      "url": "https://tieba.baidu.com/p/10707741591"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].post_id` | The unique identifier for the forum thread. |
| `results[].title` | The title of the post. |
| `results[].text` | The body text excerpt or preview of the post. |
| `results[].author_name` | The username of the account that posted the thread. |
| `results[].reply_count` | The total number of replies on the thread. |
| `results[].like_count` | The total number of likes on the thread. |
| `results[].is_pinned` | Whether the post is pinned to the top of the forum. |
| `results[].image_urls[]` | Direct URLs of images included within the post. |
| `next_page_token` | The cursor string to pass into page_token to retrieve the next page of posts. |

### Notes

- Enter the forum name in Chinese without the trailing bar character (吧).
- Pass next_page_token into page_token on subsequent calls with other parameters kept identical.
- The final page of results does not contain a next_page_token.

### Pricing

$0.063063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tieba/forum-posts.json`](../../../catalog/models/tieba/forum-posts.json) · Store page: https://www.sandbase.ai/model/tieba/forum-posts
