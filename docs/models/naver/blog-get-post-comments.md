# Naver Blog Get Post Comments API: pricing, parameters and code examples

`naver/blog-get-post-comments` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fblog-get-post-comments#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have blog_id and log_no and need reader comments; comment_count on get_post says whether there are any.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fblog-get-post-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fblog-get-post-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/blog-get-post-comments", "blog_id": "just_do_it2023", "log_no": "224420683845"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/blog-get-post-comments', {'blog_id': 'just_do_it2023', 'log_no': '224420683845'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/blog-get-post-comments", {
  "blog_id": "just_do_it2023",
  "log_no": "224420683845"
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
	result, err := c.Run(ctx, "naver/blog-get-post-comments", sandbase.Params{
		"blog_id": "just_do_it2023",
		"log_no": "224420683845",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/blog-get-post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `log_no` | string | yes | Pattern: ^[0-9]{1,20}$.  |
| `blog_id` | string | yes | Pattern: ^[A-Za-z0-9_.-]{1,64}$.  |
| `page_size` | number |  | Page size.  |

## Details

This API retrieves comments and replies for a specific Naver blog post ordered newest first. It returns comment text, author nicknames, profile picture URLs, reply depth levels, timestamps, and reaction counts. It requires the blog identifier `blog_id` and post identifier `log_no`, with optional pagination parameters.

### Use cases

- Analyzing reader feedback and audience sentiment on specific Naver blog articles.
- Monitoring incoming inquiries and responses on sponsored or brand-owned blog posts.
- Reconstructing threaded conversations and author replies under a post.
- Measuring user engagement by aggregating sympathy and antipathy reaction counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/blog-get-post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"blog_id": "just_do_it2023", "log_no": "224420683845"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `blog_id` | string | Yes | Pattern: ^[A-Za-z0-9_.-]{1,64}$. |
| `log_no` | string | Yes | Pattern: ^[0-9]{1,20}$. |
| `page` | number | No | Page. |
| `page_size` | number | No | Page size. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "blog_id": "just_do_it2023",
  "blog_no": 27253103,
  "comment_count": 25,
  "comments": [
    {
      "antipathy_count": 0,
      "comment_no": "906509687434772547",
      "comment_type": "txt",
      "contents": "오~ '왕사남' 확장판 TV 최초 방영이라니 본방 사수해야겠어요! ^^",
      "created_at": "2026-10-02T10:42:16+0000",
      "image_count": 0,
      "is_blind": false,
      "is_deleted": false,
      "is_secret": false,
      "modified_at": "2026-10-02T10:42:16+0000",
      "parent_comment_no": "906509687434772547",
      "reply_count": 0,
      "reply_level": 1,
      "sticker_id": null,
      "sympathy_count": 0,
      "user_name": "COPENHOTEL",
      "user_profile_image_url": "https://blogimgs.pstatic.net/imgs/emot/emo11.gif"
    }
  ],
  "log_no": "224420683845",
  "next_page": 2,
  "observed_at_ms": 1798333130337,
  "page": 1,
  "page_size": 20,
  "post_title": "2026년 추석 특선 영화 TV 편성표 _ 왕사남, 어쩔수가없다 확장판 TV 최초 방영",
  "reply_count": 24,
  "total_count": 49,
  "total_pages": 3
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments[]` | List of comments and replies associated with the post. |
| `comments[].comment_no` | Unique identifier string for the individual comment. |
| `comments[].contents` | Text body of the comment, which is null if the comment is secret or deleted. |
| `comments[].reply_level` | Threading depth level of the comment, where 1 indicates a top-level comment and higher values represent nested replies. |
| `comments[].parent_comment_no` | Identifier string of the top-level or parent comment that this entry replies to. |
| `comments[].created_at` | ISO 8601 timestamp with timezone offset indicating when the comment was published. |
| `comments[].sympathy_count` | Count of positive reactions or likes received by the comment. |
| `comments[].is_secret` | Boolean flag indicating whether the comment is marked as private between the author and blog owner. |
| `total_count` | Total count of all top-level comments and replies combined for the post. |
| `next_page` | Page number to fetch the next batch of comments, or null if no further pages exist. |

### Notes

- You can verify if comments exist on a post by inspecting the `comment_count` field from [naver/blog-get-post](/apis/naver/blog-get-post) before requesting comment threads.
- Paginate through results by providing integer values for `page` and `page_size`; pagination progress is tracked via `next_page` and `total_pages`.
- Deleted or secret comments remain in the `comments[]` array to preserve thread structure, but their `contents` value will be null and their respective `is_deleted` or `is_secret` flag will be true.
- Data comes from Naver Blog and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/blog-get-post-comments.json`](../../../catalog/models/naver/blog-get-post-comments.json) · Store page: https://www.sandbase.ai/model/naver/blog-get-post-comments
