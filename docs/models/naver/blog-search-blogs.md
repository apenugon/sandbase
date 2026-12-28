# Naver Blog Search Blogs API: pricing, parameters and code examples

`naver/blog-search-blogs` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fblog-search-blogs#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You know a blogger or blog name but not its blog_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fblog-search-blogs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fblog-search-blogs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/blog-search-blogs", "keyword": "제주도"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/blog-search-blogs', {'keyword': '제주도'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/blog-search-blogs", {
  "keyword": "제주도"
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
	result, err := c.Run(ctx, "naver/blog-search-blogs", sandbase.Params{
		"keyword": "제주도",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/blog-search-blogs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `keyword` | string | yes | Keyword.  |

## Details

This API searches Naver blogs and creator profiles using a text keyword. It requires a search query and accepts optional page and sort parameters. Responses return blog account metadata, profile URLs, and the unique blog identifiers needed for post retrieval.

### Use cases

- Resolving a blogger's nickname or blog title to a canonical blog_id.
- Discovering active Naver creators publishing about a specific topic or location.
- Checking whether a targeted blog holds an official verification badge.
- Collecting blog profile links and activity summaries for creator outreach campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/blog-search-blogs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "제주도"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Keyword. |
| `page` | number | No | Page. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "blogs": [
    {
      "badge": "공식 블로그",
      "blog_id": "jejudo_official",
      "blog_name": "제주특별자치도 공식블로그",
      "blog_no": 64035704,
      "nickname": "제주도",
      "profile_image_url": "https://blogpfthumb-phinf.pstatic.net/MjAyNjA3MjhfNzAg/MDAxNzg1MjA0NzM1MTY0.PDUa8nCcnHvrIF9rVGRPKwjYxZJ7BYrRvnUWvhDBVQIg.3eF746l49ABgPK-q5_-UZWaYYY8ZD_3QX4sv...",
      "status": "최근 게시물 16건",
      "url": "https://blog.naver.com/jejudo_official"
    }
  ],
  "keyword": "제주도",
  "next_page": 2,
  "observed_at_ms": 1798333133097,
  "page": 1,
  "sort": "sim",
  "total_count": 17036,
  "total_pages": 852
}
```

### Response fields

| Field | Meaning |
|---|---|
| `blogs[].blog_id` | The unique alphanumeric identifier for the Naver blog account. |
| `blogs[].blog_name` | The title of the blog as configured by the author. |
| `blogs[].nickname` | The public display name or handle of the blogger. |
| `blogs[].badge` | Verification badge text such as '공식 블로그', or null if unverified. |
| `blogs[].status` | A short summary string describing recent post counts, follower estimates, or entity type. |
| `blogs[].url` | The full web URL pointing directly to the blog's home page. |
| `total_count` | The total number of blogs matching the search keyword across all pages. |
| `next_page` | The integer page number for the subsequent page of results, or null if no further pages exist. |

### Notes

- Results can be ordered by relevance using the sort parameter set to 'sim'.
- Pagination is controlled using the 'page' parameter and tracked via 'next_page' and 'total_pages'.
- Use the extracted 'blogs[].blog_id' value to query detailed blog metadata with [naver/blog-get-blog](/apis/naver/blog-get-blog) or retrieve article feeds via [naver/blog-list-blog-posts](/apis/naver/blog-list-blog-posts).
- Data comes from Naver Blog and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/blog-search-blogs.json`](../../../catalog/models/naver/blog-search-blogs.json) · Store page: https://www.sandbase.ai/model/naver/blog-search-blogs
