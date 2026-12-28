# Juejin Article Comments API: pricing, parameters and code examples

`juejin/comments` · data API · Juejin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/juejin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=juejin%2Fcomments#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List comments from a Juejin article by providing the article URL or article ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=juejin%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=juejin%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "juejin/comments", "url": "https://juejin.cn/post/7714118505072017408"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('juejin/comments', {'url': 'https://juejin.cn/post/7714118505072017408'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("juejin/comments", {
  "url": "https://juejin.cn/post/7714118505072017408"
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
	result, err := c.Run(ctx, "juejin/comments", sandbase.Params{
		"url": "https://juejin.cn/post/7714118505072017408",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/juejin/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Juejin article link such as https://juejin.cn/post/7714118505072017408, or just the article ID in it. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint retrieves comment threads for a specific Juejin article, returning ten comments per page along with rank positions, author profiles, and engagement metrics. It requires either the full Juejin article URL or the numeric article ID. Additional pages are retrieved by providing the pagination token from the previous response.

### Use cases

- Analyze reader sentiment and feedback on technical articles.
- Track active discussions and frequent contributors across developer posts.
- Extract community questions and follow-up replies for technical research.
- Monitor comment engagement metrics such as like counts and reply counts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/juejin/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://juejin.cn/post/7714118505072017408"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Juejin article link such as https://juejin.cn/post/7714118505072017408, or just the article ID in it. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold 10 comments, and paging runs to the last comment. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 10,
  "next_page_token": "pt1.zbebbSkBoR186AbJzHsP6kGyJDjvReaBlF4Ax4GwXi0zWcYfUd9uqb0OXbR6mCgQZdpzqoYqHicNFUgbjnRq_glpcAYWy-uLOaJ3BL6Zo3toW0fdi0T6989MXvlRC1lIlnUWmiE-nmBabhtsZTRRa891d...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "juejin",
  "results": [
    {
      "author_id": "1341867349258375",
      "author_name": "妄念鹿",
      "collected_at": "2026-12-27T08:40:46+00:00",
      "id": "7723128074225255208",
      "like_count": 0,
      "platform": "juejin",
      "post_id": "7714118505072017408",
      "post_url": "https://juejin.cn/post/7714118505072017408",
      "posted_at": "2026-12-25T06:56:50+00:00",
      "rank": 1,
      "reply_count": 0,
      "text": "我也是，前端失业5个月了，之前自行探索外贸，发现真的需要人带，不然基本找不到门路，身边又没有干这个的，只能放弃了",
      "total_count": 161
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the comment. |
| `results[].text` | Text content of the comment. |
| `results[].author_name` | Display name of the comment author. |
| `results[].author_id` | User identifier of the comment author. |
| `results[].like_count` | Number of likes received on the comment. |
| `results[].reply_count` | Number of replies nested under the comment. |
| `results[].rank` | Sequential rank order of the comment. |
| `results[].total_count` | Total count of comments on the target article. |
| `next_page_token` | Token used in subsequent requests to retrieve the next page of comments. |

### Notes

- The url parameter accepts a full Juejin article link or just the numeric article ID.
- Each page contains up to 10 comments ordered by rank starting from 1.
- Pass next_page_token as the page_token value to load subsequent pages; the final page leaves next_page_token empty.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/juejin/comments.json`](../../../catalog/models/juejin/comments.json) · Store page: https://www.sandbase.ai/model/juejin/comments
