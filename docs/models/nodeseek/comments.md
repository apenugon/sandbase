# NodeSeek Post Comments API: pricing, parameters and code examples

`nodeseek/comments` · data API · NodeSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nodeseek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nodeseek%2Fcomments#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List replies from a NodeSeek post in chronological floor order using a post URL or post ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodeseek/comments", "url": "https://www.nodeseek.com/post-1098962-1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nodeseek/comments', {'url': 'https://www.nodeseek.com/post-1098962-1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nodeseek/comments", {
  "url": "https://www.nodeseek.com/post-1098962-1"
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
	result, err := c.Run(ctx, "nodeseek/comments", sandbase.Params{
		"url": "https://www.nodeseek.com/post-1098962-1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nodeseek/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A NodeSeek post link such as https://www.nodeseek.com/post-1098962-1, or just the post number 1098962. Other forms are rejected.  |
| `page_token` | string |  | Page token for category_posts and comments. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. category_posts pages hold up…  |

## Details

This endpoint returns reply comments associated with a single NodeSeek post, serving up to 10 replies per page. It requires a post URL or numeric post identifier, alongside an optional pagination token. The original opening post at floor 0 is excluded from this reply list.

### Use cases

- Track community reactions and discussion on a specific forum post.
- Archive user replies and conversation flow for targeted topics.
- Analyze user sentiment and engagement on technical forum threads.
- Inspect floor-by-floor responses to evaluate community interaction.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nodeseek/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.nodeseek.com/post-1098962-1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A NodeSeek post link such as https://www.nodeseek.com/post-1098962-1, or just the post number 1098962. Other forms are rejected. |
| `page_token` | string | No | Page token for category_posts and comments. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. category_posts pages hold up to 30 posts and comments pages up to 10 replies; each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 9,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "nodeseek",
  "results": [
    {
      "author_avatar_url": "https://www.nodeseek.com/avatar/38328.png",
      "author_id": "38328",
      "author_username": "M1ssss",
      "collected_at": "2026-12-27T08:42:02+00:00",
      "floor_number": 1,
      "id": "14644681",
      "like_count": 0,
      "platform": "nodeseek",
      "post_id": "1098962",
      "post_page_count": 1,
      "post_url": "https://www.nodeseek.com/post-1098962-1",
      "posted_at": "2026-12-01T20:13:33+00:00",
      "rank": 1,
      "text": "nb"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of reply items returned in the current response page. |
| `next_page_token` | Token to pass as page_token for the next page, or null on the final page. |
| `results[].id` | Unique numerical identifier of the reply comment. |
| `results[].author_username` | Username of the account that posted the reply. |
| `results[].author_id` | User account identifier of the reply author. |
| `results[].floor_number` | Sequential floor position of the reply within the post thread. |
| `results[].text` | Raw text content of the reply. |
| `results[].posted_at` | Timestamp showing when the reply was posted. |
| `results[].like_count` | Total count of likes received by the reply. |
| `results[].post_page_count` | Total number of reply pages available for the parent post. |

### Notes

- The url parameter accepts either a full NodeSeek post URL or just the numeric post ID.
- Floor 0 represents the opening post and is excluded from these results.
- Each page contains up to 10 replies; pass next_page_token into page_token to fetch subsequent pages.
- When the last page is reached, next_page_token is null and pagination.has_more is false.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nodeseek/comments.json`](../../../catalog/models/nodeseek/comments.json) · Store page: https://www.sandbase.ai/model/nodeseek/comments
