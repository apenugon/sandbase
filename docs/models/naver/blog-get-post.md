# Naver Blog Get Post API: pricing, parameters and code examples

`naver/blog-get-post` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fblog-get-post#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have a post URL or its blog_id and log_no (from search_posts or list_blog_posts) and need the exact title and text.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fblog-get-post#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fblog-get-post#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/blog-get-post", "blog_id": "just_do_it2023", "log_no": "224420683845"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/blog-get-post', {'blog_id': 'just_do_it2023', 'log_no': '224420683845'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/blog-get-post", {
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
	result, err := c.Run(ctx, "naver/blog-get-post", sandbase.Params{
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

Same call via the path form: `POST /v1/api/naver/blog-get-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Post URL in any Naver form: https://blog.naver.com/{blog_id}/{log_no}, https://m.blog.naver.com/{blog_id}/{log_no}, .../PostView.naver?blogId=..&logNo=.., or https://blog.naver.com/{blog_id}?Redirect=Log&logNo=...…  |
| `log_no` | string |  | Post number (logNo), e.g. 224420683845. Pattern: ^[0-9]{1,20}$.  |
| `blog_id` | string |  | Blog handle as it appears in the URL path, e.g. just_do_it2023. Pattern: ^[A-Za-z0-9_.-]{1,64}$.  |

## Details

The Naver Blog Get Post API returns the complete content and metadata of a single Naver blog post, including title, full body text, image URLs, author details, category, and comment counts. It requires either a full Naver blog post URL or a combination of the blog handle (blog_id) and post identifier (log_no).

### Use cases

- Extracting full post text and embedded image URLs from a known Naver blog post URL.
- Fetching article details using a blog_id and log_no retrieved from [naver/blog-list-blog-posts](/apis/naver/blog-list-blog-posts).
- Tracking post engagement metrics such as total comment counts over time.
- Archiving blog publication metadata, including category classifications and exact publication timestamps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/blog-get-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"blog_id": "just_do_it2023", "log_no": "224420683845"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `blog_id` | string | No | Blog handle as it appears in the URL path, e.g. just_do_it2023. Pattern: ^[A-Za-z0-9_.-]{1,64}$. |
| `log_no` | string | No | Post number (logNo), e.g. 224420683845. Pattern: ^[0-9]{1,20}$. |
| `url` | string | No | Post URL in any Naver form: https://blog.naver.com/{blog_id}/{log_no}, https://m.blog.naver.com/{blog_id}/{log_no}, .../PostView.naver?blogId=..&logNo=.., or https://blog.naver.com/{blog_id}?Redirect=Log&logNo=... Mutually exclusive with blog_id/log_no. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author_nickname": "은사자",
  "author_profile_image_url": "https://blogpfthumb-phinf.pstatic.net/MjAyNDExMDNfMTA1/MDAxNzMwNjM4MjY1MTI3.sf9Wsl4BtJgbcrKK-DZu3nsA0vdW1rUaDlCgGbNpdTMg.5X7fLyChk5BMLRsCkBQLkBiKrta_RQ1l11cq...",
  "blog_id": "just_do_it2023",
  "blog_name": "은사자의 SEE:네마",
  "blog_no": 27253103,
  "body_text": "2026년 추석 특선 영화 TV 편성표\n왕사남, 어쩔수가없다 확장판 최초 방영\n풍성한 한가위 연휴, 안방극장을 찾아오는 TV 추석 특선영화는 어떤 영화들이 있을까?\n올해는 1,693만 관객을 사로잡은 흥행작 <왕과 사는 남자>와 19분 미공개 장면이 추가된 <어쩔수가없다 확장판>이...",
  "category_name": "영화이야기",
  "category_no": 3,
  "comment_count": 49,
  "description": "2026년 추석 특선 영화 TV 편성표 왕사남, 어쩔수가없다 확장판 최초 방영 풍성한 한가위 연휴, 안방극장...",
  "editor": "smarteditor_one",
  "images": [
    "https://mblogthumb-phinf.pstatic.net/MjAyNjA5MjNfNTYg/MDAxNzkwMDk4ODQxODcy.JIL7Ipm0itV4795MBYnNd10ZViuUKnYEc3mrG7fujBsg.8y70SGH_Y41GNeJKE3kOrcW6eGBIHSVVy-xNM..."
  ],
  "log_no": "224420683845",
  "mobile_url": "https://m.blog.naver.com/just_do_it2023/224420683845",
  "observed_at_ms": 1798333417441,
  "paragraph_count": 109,
  "published_at": "2026-09-23T01:36:00.866Z",
  "published_at_ms": 1790127360866,
  "thumbnail_url": "https://blogthumb.pstatic.net/MjAyNjA5MjNfMjkw/MDAxNzkwMDk5Nzc1ODQy.HdC9zoogKONPatVCiQTDTlwXqn4_aDzly-vFA1qrAp4g.HUHPBUQ8G6f7RgN8Lt84cFpbiKaiVbZ755K9DP1vQ1Qg...",
  "title": "2026년 추석 특선 영화 TV 편성표 _ 왕사남, 어쩔수가없다 확장판 TV 최초 방영",
  "url": "https://blog.naver.com/just_do_it2023/224420683845"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The full title of the blog post. |
| `body_text` | The complete plain text content of the post with newline characters separating paragraphs. |
| `author_nickname` | The display nickname of the blog author. |
| `category_name` | The user-assigned blog category for the post. |
| `comment_count` | The total number of comments posted on the article. |
| `images[]` | Direct URLs for images embedded within the post body. |
| `published_at` | The publication date and time formatted as an ISO 8601 UTC timestamp. |
| `paragraph_count` | The total count of text paragraphs detected in the post body. |
| `editor` | The Naver SmartEditor version used to create the post, such as smarteditor_one. |

### Notes

- The 'url' parameter is mutually exclusive with the 'blog_id' and 'log_no' pair; you must supply either the URL or both identifier keys.
- Supported URL formats include desktop links (blog.naver.com/{blog_id}/{log_no}), mobile links (m.blog.naver.com/{blog_id}/{log_no}), and query-based PostView or Redirect URLs.
- To retrieve the actual text and authors of user comments, pass the post identifiers to [naver/blog-get-post-comments](/apis/naver/blog-get-post-comments).
- Data comes from Naver Blog and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/blog-get-post.json`](../../../catalog/models/naver/blog-get-post.json) · Store page: https://www.sandbase.ai/model/naver/blog-get-post
