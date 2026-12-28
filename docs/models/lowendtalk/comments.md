# LowEndTalk Discussion Replies API: pricing, parameters and code examples

`lowendtalk/comments` · data API · LowEndTalk · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lowendtalk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lowendtalk%2Fcomments#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List comments from a LowEndTalk discussion using a thread link or discussion ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lowendtalk%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lowendtalk/comments", "url": "https://lowendtalk.com/discussion/224003"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lowendtalk/comments', {'url': 'https://lowendtalk.com/discussion/224003'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lowendtalk/comments", {
  "url": "https://lowendtalk.com/discussion/224003"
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
	result, err := c.Run(ctx, "lowendtalk/comments", sandbase.Params{
		"url": "https://lowendtalk.com/discussion/224003",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lowendtalk/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A LowEndTalk discussion link such as https://lowendtalk.com/discussion/224003, with or without the title part, or just the discussion number 224003. Other forms are rejected.  |
| `page_token` | string |  | Page token for comments, the only paged action. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same url. Each page holds up to 30 replies and…  |

## Details

This endpoint returns comments posted to a specific LowEndTalk discussion thread in page order. It requires a discussion URL or numeric thread ID, with optional pagination tokens to navigate through long threads. Each reply contains author details, timestamps, plain text, and HTML formatted content.

### Use cases

- Extract user feedback and community opinions from hosting provider promotion threads.
- Monitor active discussions for customer service complaints or technical inquiries.
- Archive forum conversation histories for offline analysis and record keeping.
- Track engagement levels and member participation across specific discussion topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lowendtalk/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://lowendtalk.com/discussion/224003"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A LowEndTalk discussion link such as https://lowendtalk.com/discussion/224003, with or without the title part, or just the discussion number 224003. Other forms are rejected. |
| `page_token` | string | No | Page token for comments, the only paged action. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same url. Each page holds up to 30 replies and counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 30,
  "next_page_token": "pt1.JuSA6ETZnX8RiVlDdF-rAYOYbjtI2Ms4D67-jcAI8j_a6RQGPNyElZQOMUH9gsqV6107fAKk3iINz7Ykbqe4wkayP-L8Q-DAe0QExXwO3LNKZGG-Cm6HFa9be5cdeS8RE1b3ikxrYlXYmMZjomSAHvXsS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lowendtalk",
  "results": [
    {
      "author_username": "AiHubOne",
      "collected_at": "2026-12-27T08:41:00+00:00",
      "id": "4957538",
      "platform": "lowendtalk",
      "post_id": "224003",
      "post_url": "https://lowendtalk.com/discussion/224003",
      "posted_at": "2026-11-27T15:11:00+00:00",
      "rank": 1,
      "text": "go",
      "text_html": "<p>go</p>"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of comment records returned in the current response page. |
| `next_page_token` | Token to pass into the page_token parameter to access the next page of replies. |
| `pagination.has_more` | Boolean value indicating whether additional pages of comments remain. |
| `results[].author_username` | Forum username of the person who made the reply. |
| `results[].id` | Unique numeric identifier for the specific comment. |
| `results[].post_id` | Numeric identifier of the parent discussion thread. |
| `results[].posted_at` | Timestamp indicating when the comment appeared on the forum. |
| `results[].rank` | Sequential position of the comment within the thread. |
| `results[].text` | Plain text content of the comment body. |
| `results[].text_html` | HTML-rendered content of the comment body. |

### Notes

- Accepts a full discussion URL with or without title text, or the numeric discussion ID alone.
- Each page returns up to 30 replies; pass next_page_token into page_token to fetch subsequent pages.
- The opening post of the discussion is excluded from the reply list and requires the post detail endpoint.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lowendtalk/comments.json`](../../../catalog/models/lowendtalk/comments.json) · Store page: https://www.sandbase.ai/model/lowendtalk/comments
