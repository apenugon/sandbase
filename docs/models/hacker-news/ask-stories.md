# Hacker News Ask HN Posts API: pricing, parameters and code examples

`hacker-news/ask-stories` · data API · Hacker News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hacker-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hacker-news%2Fask-stories#inspect)

**Price:** $0.00625 per run in this example (actual price may vary) · **Modes:** sync

List the newest Ask HN submissions from Hacker News with engagement metrics and author details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00625 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00625)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hacker-news%2Fask-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hacker-news%2Fask-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hacker-news/ask-stories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hacker-news/ask-stories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hacker-news/ask-stories", {});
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
	result, err := c.Run(ctx, "hacker-news/ask-stories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hacker-news/ask-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns the latest Ask HN submissions from Hacker News, including item titles, post text, author usernames, upvote counts, and comment totals. Requests accept an optional page token to paginate through historical listings. Each page delivers up to 20 ranked posts.

### Use cases

- Monitor community questions and discussions related to software development and technology.
- Aggregate questions asked by technologists for topic modeling and sentiment analysis.
- Track engagement metrics such as points and comment totals across community queries.
- Feed an external dashboard or reader dedicated specifically to Ask HN conversations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hacker-news/ask-stories" \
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
  "action": "ask_stories",
  "count": 20,
  "next_page_token": "pt1.AH1hHZo0mQ4OM7vg0OUhVH7XPXwSbIl320lV3olOJZXlTHGZtJsdzuguYawSnt8Yx0J3fK8oFqPM9FohjPodG4XI-irJ9zbAoNqkp24yJb2XkQfqeAMNW8Hr2TIHGqUBIrLhDmb2K2Eg4DcveDBXI1jNt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hackernews",
  "results": [
    {
      "author_username": "stavarotti",
      "collected_at": "2026-12-27T14:52:28+00:00",
      "comment_count": 0,
      "id": "51073956",
      "platform": "hackernews",
      "posted_at": "2026-12-27T14:08:42+00:00",
      "rank": 1,
      "tags": [
        "story"
      ],
      "text": "I was catching up with a friend of mine and we both remarked how we use AI quite differently. He almost never uses voice while I use voice the majority of ti...",
      "title": "Ask HN: How do you use AI?",
      "upvote_count": 3,
      "url": "https://news.ycombinator.com/item?id=51073956"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the submission on Hacker News. |
| `results[].title` | The title of the Ask HN submission. |
| `results[].text` | The text content provided in the body of the post. |
| `results[].author_username` | The username of the account that submitted the post. |
| `results[].upvote_count` | The number of upvotes or points assigned to the submission. |
| `results[].comment_count` | The total count of comments on the submission. |
| `results[].rank` | The sequential numerical rank of the item on the page. |
| `results[].url` | The URL of the discussion page on Hacker News. |
| `next_page_token` | The string token used to request the subsequent page of results. |

### Notes

- Leave out page_token on the first call to retrieve the initial page of results.
- Pass next_page_token as the page_token value in subsequent requests to load the next 20 items.
- The final page of results will not include a next_page_token.

### Pricing

$0.00625 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hacker-news/ask-stories.json`](../../../catalog/models/hacker-news/ask-stories.json) · Store page: https://www.sandbase.ai/model/hacker-news/ask-stories
