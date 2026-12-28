# Bluesky Post and Reply Thread API: pricing, parameters and code examples

`bluesky/post-thread` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-thread#inspect)

**Price:** $0.00225 per run in this example (actual price may vary) · **Modes:** sync

Retrieve a Bluesky post along with its full public reply tree using a post link or AT URI. Supports limiting the total number of returned entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00225 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00225)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-thread#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-thread#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/post-thread", "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/post-thread', {'url': 'https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/post-thread", {
  "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"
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
	result, err := c.Run(ctx, "bluesky/post-thread", sandbase.Params{
		"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/post-thread` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The post for post_thread: a link such as https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l or its at:// URI; the id or url of a user_posts row works as it is.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves a single Bluesky post and all connected public replies in a single response without pagination. The initial result contains the root post, followed by nested replies that reference parent identifiers and hierarchy depth. Requests require a Bluesky post URL or AT URI, alongside an optional limit parameter.

### Use cases

- Reconstruct full conversation threads for sentiment analysis and topic modeling.
- Track user feedback and reaction metrics across every branch of a discussion.
- Archive public conversations and nested commentary originating from a specific post.
- Detect influential community replies within high-engagement threads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/post-thread" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The post for post_thread: a link such as https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l or its at:// URI; the id or url of a user_posts row works as it is. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_thread",
  "count": 515,
  "platform": "bluesky",
  "results": [
    {
      "author_avatar_url": "https://cdn.bsky.app/img/avatar/plain/did:plc:z72i7hdynmk6r22z27h6tvur/bafkreihwihm6kpd6zuwhhlro75p5qks5qtrcu55jp3gddbfjsieiv7wuka",
      "author_id": "did:plc:z72i7hdynmk6r22z27h6tvur",
      "author_name": "Bluesky",
      "author_url": "https://bsky.app/profile/bsky.app",
      "author_username": "bsky.app",
      "bookmark_count": 303,
      "comment_count": 8817,
      "depth": 0,
      "id": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l",
      "is_quote": false,
      "is_reply": false,
      "is_repost": false,
      "lang": "en",
      "like_count": 63929,
      "platform": "bluesky",
      "posted_at": "2024-10-17T07:06:51.491000+00:00",
      "quote_count": 734,
      "repost_count": 9589,
      "text": "👋  Bluesky is an open social network that gives creators independence from platforms, developers the freedom to build, and users a choice in their experience...",
      "thread_reply_count": 514,
      "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of items returned in the results array. |
| `results[].id` | The AT URI identifier of the post or reply. |
| `results[].depth` | The nesting level within the conversation tree, where 0 is the root post. |
| `results[].parent_id` | The AT URI of the post or reply that this item answers. |
| `results[].thread_reply_count` | The total number of replies in the tree, reported on the root post. |
| `results[].text` | The textual body content of the post or reply. |
| `results[].author_username` | The handle of the account that authored the item. |
| `results[].like_count` | The total number of likes received by the item. |

### Notes

- Accepts standard bsky.app web links or at:// URIs as the post URL parameter.
- The root post always appears first in the results array at depth 0.
- The full reply tree returns in a single request without pagination.
- Setting the limit parameter truncates results to the specified count without changing response structure.

### Pricing

$0.00225 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/post-thread.json`](../../../catalog/models/bluesky/post-thread.json) · Store page: https://www.sandbase.ai/model/bluesky/post-thread
