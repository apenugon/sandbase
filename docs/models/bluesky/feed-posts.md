# Bluesky Feed Posts API: pricing, parameters and code examples

`bluesky/feed-posts` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Ffeed-posts#inspect)

**Price:** variable (reference: $0.00282) · **Modes:** sync

List posts from any public Bluesky custom feed using its URL or AT-URI. Returns post text, author profiles, and engagement statistics in the feed's configured order.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00282**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Ffeed-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Ffeed-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/feed-posts", "url": "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/feed-posts', {'url': 'https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/feed-posts", {
  "url": "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot"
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
	result, err := c.Run(ctx, "bluesky/feed-posts", sandbase.Params{
		"url": "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/feed-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky feed URL, e.g. "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot", or its at:// URI.  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This endpoint retrieves posts from a public Bluesky custom feed in its native ranking order. It requires a feed web URL or AT-URI, along with an optional cursor for pagination. Each record includes post text, engagement counts, and author metadata.

### Use cases

- Track trending topics and discussions across algorithmic discovery feeds.
- Archive content and engagement metrics from curated community feeds.
- Analyze post performance and reach within specific topic-based feeds.
- Display custom feed timelines in external applications or dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/feed-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky feed URL, e.g. "https://bsky.app/profile/did:plc:z72i7hdynmk6r22z27h6tvur/feed/whats-hot", or its at:// URI. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_Rv_cMT6jsnFJF3tZOs72YA",
    "posts": [
      {
        "authorHandle": "teapainusa.bsky.social",
        "authorId": "did:plc:lketznefk3fy6cfcn33r5vr3",
        "authorImage": "https://cdn.bsky.app/img/avatar/plain/did:plc:lketznefk3fy6cfcn33r5vr3/bafkreibq5cefosck4ulxeupsn5bq4zvr4phfftp5ognsus2tczbpejgrqu",
        "authorName": "Tea Pain",
        "createdUtc": 1798294604,
        "id": "3n5lcflkfdc2o",
        "likes": 5288,
        "quotes": 54,
        "replies": 112,
        "reposts": 1202,
        "text": "Have you noticed that every time we pass an Epstein files law, Trump starts another war?"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.nextCursor` | Cursor string used to fetch the next page of feed results. |
| `data.posts[].id` | Unique identifier of the post. |
| `data.posts[].text` | Text content of the post. |
| `data.posts[].authorHandle` | Bluesky handle of the user who posted the content. |
| `data.posts[].authorName` | Display name of the author. |
| `data.posts[].likes` | Total count of likes on the post. |
| `data.posts[].reposts` | Total count of reposts on the post. |
| `data.posts[].createdUtc` | Unix epoch timestamp in seconds indicating when the post appeared. |
| `found` | Indicates whether the requested feed was successfully resolved. |

### Notes

- Accepts either standard Bluesky web URLs or at:// URIs in the url parameter.
- For pagination, pass the nextCursor value into the cursor parameter on subsequent requests.
- The found field returns false if the provided URL does not point to an accessible public feed.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00282 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/feed-posts.json`](../../../catalog/models/bluesky/feed-posts.json) · Store page: https://www.sandbase.ai/model/bluesky/feed-posts
