# SSPAI Article Search API: pricing, parameters and code examples

`sspai/search` · data API · SSPAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sspai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sspai%2Fsearch#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search SSPAI articles with titles matching a given keyword. Returns up to 20 article summaries per page along with author metadata and engagement counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sspai%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sspai/search", "keyword": "AI"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sspai/search', {'keyword': 'AI'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sspai/search", {
  "keyword": "AI"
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
	result, err := c.Run(ctx, "sspai/search", sandbase.Params{
		"keyword": "AI",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sspai/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words matched against article titles, such as AI, Mac or Notion, up to 100 characters.  |
| `page_token` | string |  | Page token for feed, search and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. feed pages hold about 10…  |

## Details

This endpoint queries SSPAI articles by matching search terms against article titles. It returns article metadata, summaries, author details, like counts, and comment counts. Requests require a keyword string and accept an optional pagination token.

### Use cases

- Monitor SSPAI coverage on specific software tools or productivity workflows.
- Retrieve article links and summaries related to technology topics.
- Analyze audience engagement metrics such as likes and comments across specific subjects.
- Aggregate recent SSPAI posts matching targeted terms into an external feed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sspai/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AI"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words matched against article titles, such as AI, Mac or Notion, up to 100 characters. |
| `page_token` | string | No | Page token for feed, search and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. feed pages hold about 10 articles and the others up to 20; each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.Glf57qgWNv8ukNews8Zn4Bg1ld8Thlwc6jskOL6aUVXkjG0cXCm8vhWRlJb4aK3O6a-evdQNFRHe2paagEBSy38_fNKI8-clNrAMZhVtsMTBHE6nmWa_X-PPKLRTZqBSqClPMzekxyiglpr9F3M4oFwcm...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "sspai",
  "results": [
    {
      "author_avatar_url": "https://cdnfile.sspai.com/2023/02/07/9b595ecad53701d071f2552a3cd1e26a.jpg",
      "author_name": "lvwzhen",
      "author_slug": "lvwzhen",
      "collected_at": "2026-12-27T08:45:24+00:00",
      "comment_count": 11,
      "cover_image": "https://cdnfile.sspai.com/2023/04/21/4c2e3c086498412b691ea244cc171310.png",
      "id": "79400",
      "is_free": true,
      "like_count": 17,
      "platform": "sspai",
      "published_at": "2023-04-21T12:08:10+00:00",
      "rank": 1,
      "summary": "刚刚把中国法律法规的数据喂给ChatGPT，做了一个「中国法律AI助手」，欢迎大家来玩👇🏻https://law-cn-ai.vercel.app",
      "title": "用 ChatGPT 做了一个  「中国法律 AI 助手」",
      "total_count": 1000,
      "url": "https://sspai.com/post/79400"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Headline of the article. |
| `results[].url` | Direct web link to the article. |
| `results[].summary` | Short text preview or excerpt of the article content. |
| `results[].author_name` | Display name of the article author. |
| `results[].like_count` | Total number of likes received by the article. |
| `results[].comment_count` | Total number of comments on the article. |
| `results[].is_free` | Boolean flag indicating whether the article is accessible without a premium membership. |
| `results[].published_at` | Timestamp indicating when the article was posted. |
| `next_page_token` | Token to pass as page_token to retrieve the subsequent set of articles. |

### Notes

- Each call returns up to 20 matching articles.
- Omit page_token on the first call, then pass next_page_token to retrieve subsequent results.
- The keyword parameter accepts a string of up to 100 characters.
- Full article body text is not included in search results.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sspai/search.json`](../../../catalog/models/sspai/search.json) · Store page: https://www.sandbase.ai/model/sspai/search
