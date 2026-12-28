# Lemmy Post Comments API: pricing, parameters and code examples

`lemmy/post-comments` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fpost-comments#inspect)

**Price:** $0.004188 per run in this example (actual price may vary) · **Modes:** sync

List comments on a specific Lemmy post, including replies, author profiles, and vote counts. Requires a post ID or full post link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fpost-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fpost-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/post-comments", "post_id": "77457883"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/post-comments', {'post_id': '77457883'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/post-comments", {
  "post_id": "77457883"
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
	result, err := c.Run(ctx, "lemmy/post-comments", sandbase.Params{
		"post_id": "77457883",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: top (default), hot, new, old or controversial.  |
| `post_id` | string | yes | Numeric post ID on instance, or the post's link such as https://lemmy.zip/post/77457883. The same post has a different ID on each server.  |
| `instance` | string |  | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too.  |
| `page_token` | string |  | Page token. Each page has 50 comments and is one call, up to 6 pages for one post. Leave it out for the first page, then pass back next_page_token as received, with the other parameters unchanged; the last page has no…  |

## Details

This endpoint returns comments from a single Lemmy post, arranged by selected sorting orders. It provides comment text, nesting depth, author identifiers, and score metrics. Requests require a numeric post ID or post URL, with optional instance selection.

### Use cases

- Analyze audience sentiment and discussion trends on Lemmy discussion threads.
- Track top-rated user responses to specific community posts.
- Monitor discussion activity and reply volumes across federated servers.
- Extract nested comment structures for community archival.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "77457883"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | Yes | Numeric post ID on instance, or the post's link such as https://lemmy.zip/post/77457883. The same post has a different ID on each server. |
| `instance` | string | No | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too. |
| `page_token` | string | No | Page token. Each page has 50 comments and is one call, up to 6 pages for one post. Leave it out for the first page, then pass back next_page_token as received, with the other parameters unchanged; the last page has no next_page_token. |
| `sort` | string | No | Order: top (default), hot, new, old or controversial. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_comments",
  "count": 50,
  "next_page_token": "pt1.2iEqpJlZWZLiJUatjVHQn0PKtcHHdkrDjUMs9MTGX6uyH5QGSJGR0AYT2DrEbJ-8xAWMjKvRjWeh32CAFNEKsycdeCHYsi2TfRQLrQTz69oqXiViPmp7QAr1_rSfGYIgcTzoH6KORVcjYNJjRjolE9oPS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_id": "9357241",
      "author_name": "TediousLength",
      "author_url": "https://lemmy.ca/u/TediousLength",
      "author_username": "TediousLength",
      "community": "memes",
      "depth": 1,
      "downvote_count": 17,
      "id": "31140186",
      "instance": "lemmy.zip",
      "origin_url": "https://lemmy.ca/comment/27350095",
      "platform": "lemmy",
      "post_id": "77457883",
      "post_title": "climate struggle means class struggle",
      "posted_at": "2026-12-23T20:49:08+00:00",
      "reply_count": 17,
      "score": 70,
      "text": "Who came up with capitalism? Accountability is for everyone.",
      "upvote_count": 87,
      "url": "https://lemmy.zip/comment/31140186"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the comment on the queried instance. |
| `results[].author_username` | Username of the account that posted the comment. |
| `results[].text` | Body text of the comment. |
| `results[].depth` | Nesting level of the comment in the reply thread. |
| `results[].score` | Net score calculated from upvotes minus downvotes. |
| `results[].reply_count` | Number of direct and nested replies to the comment. |
| `results[].posted_at` | Timestamp indicating when the comment was added. |
| `next_page_token` | Token used to retrieve the subsequent page of comments. |

### Notes

- Input post_id accepts either a numeric ID or a full post URL.
- Each page returns up to 50 comments, with a maximum of 300 comments across 6 pages for a single post.
- Pass next_page_token into page_token to fetch subsequent pages until next_page_token is null.
- The instance parameter defaults to lemmy.zip, as servers such as lemmy.world block direct external queries.

### Pricing

$0.004188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/post-comments.json`](../../../catalog/models/lemmy/post-comments.json) · Store page: https://www.sandbase.ai/model/lemmy/post-comments
