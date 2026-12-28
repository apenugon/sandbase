# Threads Post Search V2 API: pricing, parameters and code examples

`threads/web/search-posts-v2` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fsearch-posts-v2#inspect)

**Price:** $0.004 per call · **Modes:** sync

Search top posts on Threads by keyword, exact phrase, and custom timestamp ranges.

## Pricing

- **$0.004 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-posts-v2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-posts-v2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/search-posts-v2", "query": "bitcoin"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/search-posts-v2', {'query': 'bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/web/search-posts-v2", {
  "query": "bitcoin"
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
	result, err := c.Run(ctx, "threads/web/search-posts-v2", sandbase.Params{
		"query": "bitcoin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/web/search-posts-v2` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search query  |
| `end_time` | integer |  | End time in Unix seconds  |
| `end_cursor` | string |  | Pagination cursor  |
| `start_time` | integer |  | Start time in Unix seconds  |
| `exact_match` | boolean |  | Match the exact phrase  |

## Details

Search Threads posts matching specified keywords or exact phrases. The endpoint supports filtering by Unix timestamp ranges and returns matching post captions, engagement metrics, and author profiles. Use the returned cursor to step through subsequent result pages.

### Use cases

- Track public sentiment and brand mentions across top Threads discussions.
- Monitor engagement metrics such as likes, reposts, and replies for trending industry keywords.
- Analyze historical post discussions within specific Unix timestamp intervals.
- Collect verified creator posts and profile details around targeted subject matters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/search-posts-v2" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bitcoin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query |
| `end_cursor` | string | No | Pagination cursor |
| `exact_match` | boolean | No | Match the exact phrase |
| `start_time` | integer | No | Start time in Unix seconds |
| `end_time` | integer | No | End time in Unix seconds |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "has_more": false,
  "next_cursor": null,
  "results": [
    {
      "post": {
        "accessibility_caption": null,
        "canonical_url": null,
        "caption": {
          "pk": "18196026040408797",
          "text": "Before you make fun of a kid for believing in Santa, just remember grown adults believed bitcoin was going to $200,000 this year."
        },
        "caption_is_edited": false,
        "carousel_media": [],
        "code": "DhVoDe4keQ3",
        "detected_language": "en",
        "has_audio": null,
        "id": "4059326800324584503_63447210123",
        "image_versions2": {
          "candidates": []
        },
        "like_count": 21675,
        "media_type": 19,
        "original_height": 612,
        "original_width": 612,
        "permalink": "https://www.threads.com/@dougboneparth/post/DhVoDe4keQ3",
        "pk": "4059326800324584503",
        "product_type": "text_post",
        "taken_at": 1798129485,
        "text_post_app_info": {
          "direct_reply_count": 198,
          "is_reply": false,
          "quote_count": 17,
          "reply_control": "everyone",
          "repost_count": 466,
          "reshare_count": 271
        },
        "user": {
          "full_name": "Douglas A. Boneparth",
          "id": "63447210123",
          "is_verified": true,
          "pk": "63447210123",
          "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/v/t51.2885-19/357784319_1011146510320454_5740602991252157055_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=110&_nc_map=urlg...",
          "username": "dougboneparth"
        },
        "video_versions": null
      },
      "user": {
        "full_name": "Douglas A. Boneparth",
        "id": "63447210123",
        "is_verified": true,
        "pk": "63447210123",
        "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/v/t51.2885-19/357784319_1011146510320454_5740602991252157055_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=110&_nc_map=urlg...",
        "username": "dougboneparth"
      }
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_more` | Indicates whether more result pages are available. |
| `next_cursor` | Cursor token to request the next page of search results, or null when on the final page. |
| `results[].post.pk` | Unique numeric identifier for the post. |
| `results[].post.caption.text` | Full text body of the post. |
| `results[].post.like_count` | Total count of likes received on the post. |
| `results[].post.taken_at` | Unix timestamp in seconds indicating when the post occurred. |
| `results[].post.text_post_app_info.direct_reply_count` | Count of direct replies to the post. |
| `results[].post.text_post_app_info.repost_count` | Total number of reposts for the post. |
| `results[].user.username` | Threads handle of the account authoring the post. |
| `results[].user.is_verified` | Boolean flag indicating whether the post author has a verified account. |

### Notes

- Leave end_cursor empty for the first request, then pass next_cursor from the preceding response to paginate.
- Pagination cursors remain valid for one hour.
- When providing time filters, use integer Unix timestamps in seconds where end_time must be greater than or equal to start_time.

### Pricing

$0.004 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/web/search-posts-v2.json`](../../../../catalog/models/threads/web/search-posts-v2.json) · Store page: https://www.sandbase.ai/model/threads/web/search-posts-v2
