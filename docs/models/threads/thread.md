# Threads Thread Posts API: pricing, parameters and code examples

`threads/thread` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fthread#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve all connected posts in a conversation thread on Threads from a post URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fthread#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fthread#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/thread", "url": "https://www.threads.com/@openai/post/DW7RXR7EnRC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/thread', {'url': 'https://www.threads.com/@openai/post/DW7RXR7EnRC'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/thread", {
  "url": "https://www.threads.com/@openai/post/DW7RXR7EnRC"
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
	result, err := c.Run(ctx, "threads/thread", sandbase.Params{
		"url": "https://www.threads.com/@openai/post/DW7RXR7EnRC",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/thread` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full post URL (e.g., https://www.threads.com/@username/post/POST_CODE) for post_detail, comments, thread and post_activity actions. threads.net links and short links such as…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint extracts the complete chain of posts belonging to a Threads thread. It requires a URL for any post contained within the target thread. Responses deliver the post sequence along with author profiles, text, media attachments, and engagement statistics.

### Use cases

- Archive full multi-post narratives and context from creator accounts.
- Analyze sentiment and discussion flow across connected sequence posts.
- Track engagement numbers such as likes, reposts, and quotes across an entire thread.
- Collect media URLs and alternative text descriptions associated with thread items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/thread" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.threads.com/@openai/post/DW7RXR7EnRC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full post URL (e.g., https://www.threads.com/@username/post/POST_CODE) for post_detail, comments, thread and post_activity actions. threads.net links and short links such as https://www.threads.com/t/<post code> also work for thread and post_activity; for thread, the URL of any post in the thread returns the whole thread. The comments action does not guarantee extraction of all nested comment threads. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "thread",
  "count": 1,
  "platform": "threads",
  "results": [
    {
      "author_avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-19/788716177_18115256264517701_8401817653356104064_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key...",
      "author_id": "63299409527",
      "author_is_private": false,
      "author_is_verified": true,
      "author_name": "OpenAI",
      "author_username": "openai",
      "code": "DW7RXR7EnRC",
      "comment_count": 28,
      "counts_hidden": false,
      "id": "3871764671238403138",
      "image_count": 1,
      "image_urls": [
        "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/661617063_18096549797517701_8389667311012176678_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=102&_nc_map=urlgen_..."
      ],
      "is_edited": false,
      "is_federated": false,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "language": "en",
      "like_count": 219,
      "media": [
        {
          "alt_text": "Photo by OpenAI on April 09, 2026.",
          "height": 1753,
          "type": "image",
          "url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/661617063_18096549797517701_8389667311012176678_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=102&_nc_map=urlgen_...",
          "width": 1403
        }
      ],
      "media_type": "image",
      "media_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/661617063_18096549797517701_8389667311012176678_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=102&_nc_map=urlgen_...",
      "platform": "threads",
      "posted_at": "2026-04-09T21:32:18+00:00",
      "quote_count": 9,
      "reply_control": "everyone",
      "repost_count": 23,
      "share_count": 11,
      "text": "There’s a new Pro tier in town. \n\nTo celebrate the launch, we’re increasing Codex usage for a limited time through May 31st so that Pro $100 subscribers get ...",
      "thread_full_text": "There’s a new Pro tier in town. \n\nTo celebrate the launch, we’re increasing Codex usage for a limited time through May 31st so that Pro $100 subscribers get ...",
      "thread_id": "18294751072303834",
      "thread_length": 1,
      "thread_position": 1,
      "url": "https://www.threads.com/@openai/post/DW7RXR7EnRC",
      "video_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].author_username` | Username of the account that authored the post. |
| `results[].text` | Body text of the post. |
| `results[].thread_position` | Numerical position of the post within the overall thread. |
| `results[].thread_length` | Total count of posts that make up the full thread. |
| `results[].like_count` | Number of likes recorded for the post. |
| `results[].comment_count` | Number of comments and replies on the post. |
| `results[].media[].url` | Direct URL to an image or media asset attached to the post. |
| `results[].posted_at` | Timestamp indicating when the post was posted in ISO 8601 format. |

### Notes

- Accepts standard threads.com post URLs, threads.net links, and short URLs using the /t/ path.
- Providing the URL of any single post in a thread returns the entire thread chain.
- The limit parameter restricts the maximum count of returned posts in the results array.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/thread.json`](../../../catalog/models/threads/thread.json) · Store page: https://www.sandbase.ai/model/threads/thread
