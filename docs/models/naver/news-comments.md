# Naver News Article Comments API: pricing, parameters and code examples

`naver/news-comments` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fnews-comments#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Get reader comments and reaction metrics for a specific Naver News article URL. Returns up to 50 comments sorted by popularity, date, or reply count.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fnews-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fnews-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/news-comments", "url": "https://n.news.naver.com/mnews/article/028/0002837925"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/news-comments', {'url': 'https://n.news.naver.com/mnews/article/028/0002837925'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/news-comments", {
  "url": "https://n.news.naver.com/mnews/article/028/0002837925"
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
	result, err := c.Run(ctx, "naver/news-comments", sandbase.Params{
		"url": "https://n.news.naver.com/mnews/article/028/0002837925",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/news-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Naver News article link such as https://n.news.naver.com/mnews/article/001/0016511546, the url on news rows.  |
| `sort` | string |  | top (default, most liked first), newest, oldest or most_replied.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns up to 50 reader comments from a single Naver News article link. It accepts a news article URL along with optional sorting parameters and item limits. Each result provides the comment text, masked author name, timestamps, and reaction tallies such as likes and dislikes.

### Use cases

- Analyze public sentiment and audience reactions to major breaking news stories.
- Inspect the most upvoted reader opinions on editorial and political coverage.
- Monitor engagement metrics including like-to-dislike ratios across news topics.
- Archive reader discussions and top feedback for media research studies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/news-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://n.news.naver.com/mnews/article/028/0002837925"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Naver News article link such as https://n.news.naver.com/mnews/article/001/0016511546, the url on news rows. |
| `sort` | string | No | top (default, most liked first), newest, oldest or most_replied. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "news_comments",
  "count": 50,
  "platform": "naver",
  "results": [
    {
      "author_name": "vodk****",
      "dislike_count": 4,
      "id": "913957426292588569",
      "is_secret": false,
      "like_count": 18,
      "platform": "naver",
      "post_id": "028_0002837925",
      "posted_at": "2026-12-21T17:26:23+00:00",
      "rank": 1,
      "reply_count": 0,
      "text": "이 모든게 청래때문이지 따지고보면. 인간이 참 뻔뻔스러워. 경선서지고도 지도부를 쉬지않고 흔들어.",
      "total_count": 818
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of comment records returned in this response. |
| `results[].id` | The unique identifier of the comment. |
| `results[].author_name` | The masked username of the commenter. |
| `results[].text` | The text content of the reader comment. |
| `results[].like_count` | The number of upvotes or likes received by the comment. |
| `results[].dislike_count` | The number of downvotes or dislikes received by the comment. |
| `results[].reply_count` | The count of direct replies attached to the comment. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the comment appeared. |
| `results[].total_count` | The overall number of comments logged across the entire article. |

### Notes

- The url parameter must be a full Naver News article link, such as https://n.news.naver.com/mnews/article/028/0002837925.
- Returns at most 50 comments in a single call with no next-page pagination options available.
- Author usernames are partially masked by Naver for commenter privacy.
- Setting the limit parameter only trims the results down from the maximum 50 and does not fetch extra entries.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/news-comments.json`](../../../catalog/models/naver/news-comments.json) · Store page: https://www.sandbase.ai/model/naver/news-comments
