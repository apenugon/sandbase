# Hacker News Show HN Posts API: pricing, parameters and code examples

`hacker-news/show-stories` · data API · Hacker News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hacker-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hacker-news%2Fshow-stories#inspect)

**Price:** $0.00625 per run in this example (actual price may vary) · **Modes:** sync

List the newest Show HN posts on Hacker News with ranks, vote counts, links, and submission details using cursor-based pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00625 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00625)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hacker-news%2Fshow-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hacker-news%2Fshow-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hacker-news/show-stories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hacker-news/show-stories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hacker-news/show-stories", {});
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
	result, err := c.Run(ctx, "hacker-news/show-stories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hacker-news/show-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

Retrieve the newest Show HN submissions from Hacker News along with engagement metrics, discussion links, and author details. The endpoint returns 20 items per page starting from rank 1. Omit the page token for the initial query and supply the returned token to retrieve successive pages.

### Use cases

- Track newly launched community projects and developer tools as they appear on Hacker News.
- Aggregate links and submission text for product discovery feeds.
- Monitor initial upvote counts and comment counts on new Show HN submissions.
- Identify active founders and developers sharing work within the Hacker News community.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hacker-news/show-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "show_stories",
  "count": 20,
  "next_page_token": "pt1.1mxV0uPCrBm8hw3RlAc0AD5LmTlrkYrtEmXB6qcx3sqRW-WZQhH3TEi5b8NfbGGhk9pXiq5-49gHeAELyHwvciC6xzRmW7vNW1DdgTLfil5iSWsZ2R7akEJ3L-TqHKDfsooFnK0Gr0WSRdHbnTYGlyZOt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hackernews",
  "results": [
    {
      "author_username": "c_st",
      "collected_at": "2026-12-27T14:52:26+00:00",
      "comment_count": 0,
      "external_url": "https://christian-stangier.com/tng/walk/",
      "id": "51074292",
      "platform": "hackernews",
      "posted_at": "2026-12-27T14:41:10+00:00",
      "rank": 1,
      "tags": [
        "story"
      ],
      "title": "Show HN: Enterprise-D · An independent 3D walkthrough",
      "upvote_count": 2,
      "url": "https://news.ycombinator.com/item?id=51074292"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Pagination token to provide in the subsequent request for the next batch of posts. |
| `results[].id` | Unique identifier for the Hacker News submission item. |
| `results[].rank` | Current display position of the post in the Show HN feed starting from 1. |
| `results[].title` | Title of the submitted Show HN post. |
| `results[].url` | Web address of the discussion thread on Hacker News. |
| `results[].external_url` | Target link of the project or external website, which is absent on pure text submissions. |
| `results[].text` | Body text included with the submission, present when the author adds an accompanying description. |
| `results[].upvote_count` | Total points accumulated by the post. |
| `results[].comment_count` | Total number of comments on the submission. |
| `results[].author_username` | Hacker News username of the account that submitted the post. |

### Notes

- Each page returns up to 20 posts ordered by recent ranking.
- Provide next_page_token from the previous response as page_token to fetch the next page.
- The external_url and text attributes are optional and may be absent depending on the submission structure.
- The final page of results contains no next_page_token.

### Pricing

$0.00625 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hacker-news/show-stories.json`](../../../catalog/models/hacker-news/show-stories.json) · Store page: https://www.sandbase.ai/model/hacker-news/show-stories
