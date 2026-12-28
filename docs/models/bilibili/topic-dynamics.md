# Bilibili Posts Under a Topic API: pricing, parameters and code examples

`bilibili/topic-dynamics` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Ftopic-dynamics#inspect)

**Price:** $0.036 per run in this example (actual price may vary) · **Modes:** sync

List posts categorized under a specific Bilibili topic using its topic ID or URL. Returns post details, author profiles, engagement counts, and media URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.036 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftopic-dynamics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftopic-dynamics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/topic-dynamics", "topic_id": "61457"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/topic-dynamics', {'topic_id': '61457'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/topic-dynamics", {
  "topic_id": "61457"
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
	result, err := c.Run(ctx, "bilibili/topic-dynamics", sandbase.Params{
		"topic_id": "61457",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/topic-dynamics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | latest (default) lists the newest posts first; hot lists only the posts Bilibili picks as hot, and can be empty for a small topic. Keep it the same on every page.  |
| `topic_id` | string | yes | Numeric topic ID, the id of a topic_search row, or a topic link such as https://www.bilibili.com/v/topic/detail/?topic_id=61457.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 20 posts per page. Tokens last 24 hours and each page…  |

## Details

This endpoint retrieves up to 20 posts tagged with a specific Bilibili topic per page. It requires a topic ID or topic URL, along with an optional sort order. Paginated requests require passing the token from the previous response into subsequent calls.

### Use cases

- Track community discussions and audience reactions around trending event topics.
- Collect video and image posts for media research within specific interest categories.
- Monitor mentions of specific games or brands tagged under designated topic IDs.
- Archive public user activity and engagement metrics across niche topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/topic-dynamics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic_id": "61457"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic_id` | string | Yes | Numeric topic ID, the id of a topic_search row, or a topic link such as https://www.bilibili.com/v/topic/detail/?topic_id=61457. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 20 posts per page. Tokens last 24 hours and each page is one call. |
| `sort` | string | No | latest (default) lists the newest posts first; hot lists only the posts Bilibili picks as hot, and can be empty for a small topic. Keep it the same on every page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_dynamics",
  "count": 20,
  "next_page_token": "pt1.84y4CEoG9VuKyuAyL5P3NNgVt2jG4Yhnfs-sDKr9ETJSqqVxS69CD434cByTunoDFlCm_95JXxLVTiuZEHpp9Lk5MiWZN1HHTD8mefHbkVQNts1Djxa3uI8JqO6fDG821LcZYXzSBDq19wE2zgomKXXSS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "author_avatar_url": "https://i0.hdslb.com/bfs/face/427d48f8b03b81c340e2d2cb00fa0463bd53fda8.jpg",
      "author_id": "651768075",
      "author_is_verified": false,
      "author_name": "帝景梅",
      "author_url": "https://space.bilibili.com/651768075",
      "author_username": "帝景梅",
      "comment_count": 0,
      "dynamic_type": "DRAW",
      "id": "1286572511692062745",
      "image_count": 6,
      "image_urls": [
        "https://i0.hdslb.com/bfs/new_dyn/34abd580cf2aaf11081507de0be65bc2651768075.jpg"
      ],
      "is_paid": false,
      "is_pinned": false,
      "is_repost": false,
      "is_truncated": false,
      "like_count": 0,
      "media_type": "image",
      "platform": "bilibili",
      "posted_at": "2026-12-27T17:18:26+00:00",
      "repost_count": 0,
      "text": "刚过了这版本剧情 这个双主角同行的开头加派蒙也一起跟着的设定 感觉原神动画是讲的新世界吧 我要在这当古人了[星绘·沐春灼华 应援装扮_复活]",
      "type": "dynamic",
      "url": "https://t.bilibili.com/1286572511692062745"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of posts returned in the current response page. |
| `next_page_token` | Token to supply as page_token in the next request to fetch the subsequent page. |
| `pagination.has_more` | Whether additional pages of posts are available for this topic. |
| `results[].id` | Unique identifier of the post. |
| `results[].author_name` | Display name of the author. |
| `results[].text` | Text content included in the post. |
| `results[].media_type` | Type of attached media, such as image or video. |
| `results[].like_count` | Total count of likes on the post. |
| `results[].video_id` | BV video identifier for video-based posts. |
| `results[].image_urls[]` | Direct URL for an image attached to the post. |

### Notes

- The topic_id parameter accepts a numeric ID, a topic search row ID, or a complete Bilibili topic URL.
- Each page returns up to 20 posts; provide next_page_token as page_token with unchanged parameters to retrieve the next page.
- The sort parameter defaults to latest; setting it to hot returns only platform-selected posts and can return an empty list for smaller topics.
- Page tokens expire after 24 hours.

### Pricing

$0.036 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/topic-dynamics.json`](../../../catalog/models/bilibili/topic-dynamics.json) · Store page: https://www.sandbase.ai/model/bilibili/topic-dynamics
