# Threads Post Activity API: pricing, parameters and code examples

`threads/post-activity` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fpost-activity#inspect)

**Price:** $0.001896 per run in this example (actual price may vary) · **Modes:** sync

List user interactions such as likes, reposts, and quotes for a given Threads post URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001896 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001896)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fpost-activity#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fpost-activity#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/post-activity", "url": "https://www.threads.com/@openai/post/DW7RXR7EnRC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/post-activity', {'url': 'https://www.threads.com/@openai/post/DW7RXR7EnRC'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/post-activity", {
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
	result, err := c.Run(ctx, "threads/post-activity", sandbase.Params{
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

Same call via the path form: `POST /v1/api/threads/post-activity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full post URL (e.g., https://www.threads.com/@username/post/POST_CODE) for post_detail, comments, thread and post_activity actions. threads.net links and short links such as…  |
| `type` | string |  | Which activity post_activity returns: like, repost or quote. Leave it out or pass all to get the three mixed together.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 100 rows; the row count varies, so a…  |

## Details

This endpoint retrieves engagement activity for a specified Threads post, detailing accounts that interacted with it. It requires a post URL and accepts optional parameters to filter by interaction type and paginate through results.

### Use cases

- Audit user engagement types on specific brand announcements.
- Identify influential accounts that reposted or liked a post.
- Track the chronological distribution of post interactions over time.
- Filter engagement records specifically for quotes or reposts to evaluate reach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/post-activity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.threads.com/@openai/post/DW7RXR7EnRC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full post URL (e.g., https://www.threads.com/@username/post/POST_CODE) for post_detail, comments, thread and post_activity actions. threads.net links and short links such as https://www.threads.com/t/<post code> also work for thread and post_activity; for thread, the URL of any post in the thread returns the whole thread. The comments action does not guarantee extraction of all nested comment threads. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 100 rows; the row count varies, so a short page is not the end. Tokens last 24 hours; the last page has no next_page_token. |
| `type` | string | No | Which activity post_activity returns: like, repost or quote. Leave it out or pass all to get the three mixed together. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_activity",
  "count": 100,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "threads",
  "results": [
    {
      "acted_at": "2026-11-18T18:49:41+00:00",
      "avatar_url": "https://scontent-lax7-1.cdninstagram.com/v/t51.82787-19/849379387_18144014410542505_315048781548273324_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=108&_nc_map=url...",
      "display_name": "biswanath hembarm",
      "is_private": false,
      "platform": "threads",
      "post_stats": {
        "comment_count": 28,
        "like_count": 219,
        "quote_count": 9,
        "repost_count": 23,
        "url": "https://www.threads.com/@openai/post/DW7RXR7EnRC",
        "view_count": 32924
      },
      "type": "like",
      "url": "https://www.threads.com/@biswanathhembarm",
      "user_id": "16219974504",
      "username": "biswanathhembarm"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token for retrieving the subsequent page of activity, or null when no more pages exist. |
| `results[].acted_at` | Timestamp indicating when the interaction occurred, formatted in ISO 8601. |
| `results[].type` | Classification of the interaction, such as like, repost, or quote. |
| `results[].username` | The unique Threads handle of the interacting account. |
| `results[].display_name` | The visible profile name of the interacting user. |
| `results[].is_private` | Flag indicating whether the interacting account is set to private. |
| `results[].post_stats.like_count` | Total count of likes on the target post at the time of retrieval. |
| `results[].post_stats.view_count` | Total view count recorded for the target post. |

### Notes

- Accepts standard threads.com URLs, threads.net links, and short URLs.
- Activity can be filtered by setting type to like, repost, or quote, or left blank to return all types.
- Pagination tokens remain valid for 24 hours, with each page returning up to 100 rows.

### Pricing

$0.001896 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/post-activity.json`](../../../catalog/models/threads/post-activity.json) · Store page: https://www.sandbase.ai/model/threads/post-activity
