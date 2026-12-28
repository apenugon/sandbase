# SSPAI Homepage Recommended Feed API: pricing, parameters and code examples

`sspai/feed` · data API · SSPAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sspai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sspai%2Ffeed#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List recommended articles from the SSPAI front page with metadata including title, author, summary, and engagement counts. Accepts an optional pagination token to browse through older entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Ffeed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Ffeed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sspai/feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sspai/feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sspai/feed", {});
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
	result, err := c.Run(ctx, "sspai/feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sspai/feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for feed, search and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. feed pages hold about 10…  |

## Details

This endpoint returns front-page recommended articles from SSPAI, ordered as displayed on the site. Each entry includes metadata such as titles, URLs, summaries, author details, like counts, and comment counts. Use the optional pagination token to retrieve subsequent batches of articles.

### Use cases

- Monitor trending technology articles and editorial picks from the SSPAI homepage.
- Track engagement metrics like comments and likes for front-page featured content.
- Discover new authors and topics appearing across SSPAI recommendations.
- Extract article URLs for retrieval through detail endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sspai/feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for feed, search and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. feed pages hold about 10 articles and the others up to 20; each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "feed",
  "count": 10,
  "next_page_token": "pt1.w6ejD8sul9BVwSE9XX1xXk75lffJfP_BtmU2yXrAZwHUfdmGm7ienxuInua2TcuTW6pTz2tthL5p3vbRownj6N_YMs-doMe2PHLIS_iRuEGhtkzxtvwsJe79JkpnTZrQjJ2GXXuoAxcqAGbONLOXoSbpU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "sspai",
  "results": [
    {
      "author_avatar_url": "https://cdnfile.sspai.com/article/02c1b4c9-ffb3-b89b-9fe1-bdc9abbc5d43.jpeg",
      "author_name": "玉树芝兰",
      "author_slug": "a5xddvxl",
      "collected_at": "2026-12-27T08:45:23+00:00",
      "comment_count": 1,
      "cover_image": "https://cdnfile.sspai.com/2026/12/24/cd84818b646c7161bc9753f772c7f2da.png",
      "id": "121442",
      "is_free": true,
      "like_count": 4,
      "platform": "sspai",
      "published_at": "2026-12-27T07:30:07+00:00",
      "rank": 1,
      "summary": "AI 会变成一个越来越大的乘数；而决定这道乘法最终能把你带向何方的，终究是乘号另一边的那个你自己",
      "title": "都在劝你「睡大觉」等更强的 AI，年轻人真能躺平吗？",
      "total_count": 20705,
      "url": "https://sspai.com/post/121442"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque token used as the page_token input to retrieve the next page of results. |
| `pagination.has_more` | Boolean indicating whether additional pages of articles remain. |
| `results[].id` | Unique numeric identifier for the article. |
| `results[].title` | Headline of the recommended article. |
| `results[].url` | Direct URL to view the article on SSPAI. |
| `results[].summary` | Brief excerpt or synopsis of the article text. |
| `results[].author_name` | Display name of the author. |
| `results[].is_free` | Boolean flag indicating whether the article is publicly accessible or restricted to members. |
| `results[].like_count` | Total number of likes received by the article. |
| `results[].comment_count` | Total number of comments left on the article. |

### Notes

- Leave page_token empty for the first page, and supply next_page_token from the previous response for subsequent pages.
- Each page yields approximately 10 articles in recommendation order.
- This endpoint provides summaries and cover image links, but full body content requires fetching the specific article detail.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sspai/feed.json`](../../../catalog/models/sspai/feed.json) · Store page: https://www.sandbase.ai/model/sspai/feed
