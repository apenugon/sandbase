# Juejin Article Search API: pricing, parameters and code examples

`juejin/search` · data API · Juejin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/juejin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=juejin%2Fsearch#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

Search Juejin articles by keyword with rankings, engagement metrics, and tag metadata. Supports sorting by relevance, latest, or popular.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=juejin%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=juejin%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "juejin/search", "keyword": "前端性能优化"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('juejin/search', {'keyword': '前端性能优化'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("juejin/search", {
  "keyword": "前端性能优化"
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
	result, err := c.Run(ctx, "juejin/search", sandbase.Params{
		"keyword": "前端性能优化",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/juejin/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of the articles: relevance (the default), latest (favors recent articles, not in strict date order) or popular.  |
| `keyword` | string | yes | Search words, up to 200 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns article listings from Juejin matching a text query, providing up to 20 results per page. Each entry includes metadata such as post title, excerpt, author details, view count, and social metrics. Requests require a keyword and accept optional parameters for sorting and pagination tokens.

### Use cases

- Track trending technical topics and tutorials across the Juejin developer community.
- Monitor engagement benchmarks like bookmarks and views for specific programming terms.
- Gather post links and IDs to fetch full contents using the article detail endpoint.
- Analyze which author accounts produce top-ranked content for specific technologies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/juejin/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "前端性能优化"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words, up to 200 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |
| `sort` | string | No | Order of the articles: relevance (the default), latest (favors recent articles, not in strict date order) or popular. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.BYWwNE-RlTmhsPB1EMM9Aq-k2K-6pHEYhS__ou5m3fr7kzTzafTWAhE2zsgZ6dhcHLCmoQlDvZX3vxlqVWSoKLfaeLwN1eZlvN8ABZ4pU2GE2iAobZMKqwZCMnF1RWcW2FXUUkl-lAZdA_kReVP7SvKuJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "juejin",
  "results": [
    {
      "author_id": "413072100963847",
      "author_name": "Cassie1492949236626",
      "bookmark_count": 149,
      "collected_at": "2026-12-27T08:40:41+00:00",
      "comment_count": 2,
      "excerpt": "在之前的开发中，经常会接触到前端性能优化的问题，这段时间看了一系列大佬的课程与博客，下面主要对前端性能优化进行一个总结。 用户首先在浏览器中输入一个url，浏览器中的核心代码会将url进行拆分解析。浏览器会将domain发送到dns服务器，dns服务器会根据domain查询对应…",
      "id": "6844903639115366408",
      "like_count": 134,
      "platform": "juejin",
      "posted_at": "2018-07-16T09:10:19+00:00",
      "rank": 1,
      "tags": [
        "JavaScript"
      ],
      "title": "前端性能优化",
      "url": "https://juejin.cn/post/6844903639115366408",
      "view_count": 8282
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the Juejin article. |
| `results[].title` | Headline title of the article. |
| `results[].url` | Direct URL link to the article on Juejin. |
| `results[].rank` | Position index of the article within the search result set. |
| `results[].posted_at` | Timestamp indicating when the article appeared on the platform. |
| `results[].author_name` | Display name of the author. |
| `results[].view_count` | Total count of views accumulated by the article. |
| `results[].like_count` | Total count of likes received by the article. |
| `results[].tags[]` | Topic categories and tags associated with the article. |
| `next_page_token` | Pagination token required to retrieve the subsequent page of search results. |

### Notes

- Pass next_page_token back as page_token without altering other parameters to retrieve consecutive pages.
- Duplicate articles can appear across page boundaries, so deduplication by id is recommended.
- The latest sort option favors recent posts without strictly guaranteeing chronological order.
- Queries with rare keywords may return loosely related articles rather than an empty result set.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/juejin/search.json`](../../../catalog/models/juejin/search.json) · Store page: https://www.sandbase.ai/model/juejin/search
