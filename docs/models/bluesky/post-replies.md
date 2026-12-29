# Bluesky Post Replies API: pricing, parameters and code examples

`bluesky/post-replies` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-replies#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

List direct replies to a Bluesky post using its URL or AT URI. Returns reply text, author details, and engagement metrics.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/post-replies", "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/post-replies', {'url': 'https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/post-replies", {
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
	result, err := c.Run(ctx, "bluesky/post-replies", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bluesky/post-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI.  |

## Details

This endpoint returns direct replies to a specific Bluesky post based on its web URL or AT URI. Each reply entry includes the text content, author metadata, and counts for likes, quotes, replies, and reposts.

### Use cases

- Analyze audience feedback and sentiment across discussion threads.
- Track engagement metrics on responses to public announcements.
- Extract participant handles and profile identifiers from active conversations.
- Archive customer inquiries and community responses for external support logs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/post-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "posts": [
      {
        "authorHandle": "bsky.app",
        "authorId": "did:plc:z72i7hdynmk6r22z27h6tvur",
        "authorImage": "https://cdn.bsky.app/img/avatar/plain/did:plc:z72i7hdynmk6r22z27h6tvur/bafkreihwihm6kpd6zuwhhlro75p5qks5qtrcu55jp3gddbfjsieiv7wuka",
        "authorName": "Bluesky",
        "createdUtc": 1729148846,
        "id": "3l6ovfftinx2m",
        "likes": 3246,
        "quotes": 41,
        "replies": 63,
        "reposts": 283,
        "text": "• Anyone can create and subscribe to feeds. There are 50k+ feeds here, like posts from mutuals, news, or cat photos!\n\nbsky.app/feeds\n\n• The Discover feed sho..."
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested post was found. |
| `data.posts[]` | List of direct reply posts in the thread. |
| `data.posts[].id` | Record key identifier for the reply post. |
| `data.posts[].text` | Full text body of the reply post. |
| `data.posts[].authorHandle` | Bluesky handle of the account that posted the reply. |
| `data.posts[].authorId` | Decentralized identifier (DID) of the reply author. |
| `data.posts[].authorName` | Display name of the reply author. |
| `data.posts[].createdUtc` | Unix timestamp in seconds recording when the reply was posted. |
| `data.posts[].likes` | Total count of likes on the reply post. |
| `data.posts[].reposts` | Total count of reposts for the reply post. |

### Notes

- Accepts standard Bluesky post URLs (https://bsky.app/profile/.../post/...) or internal at:// URIs.
- Returns a single sample of replies for large threads, with no additional pages available.
- If the post has no responses, data.posts returns an empty list.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/post-replies.json`](../../../catalog/models/bluesky/post-replies.json) · Store page: https://www.sandbase.ai/model/bluesky/post-replies
