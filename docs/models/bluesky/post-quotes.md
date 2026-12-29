# Bluesky Post Quotes API: pricing, parameters and code examples

`bluesky/post-quotes` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-quotes#inspect)

**Price:** variable (reference: $0.00085) · **Modes:** sync

List posts that quote a specific Bluesky post using its web URL or AT Protocol URI.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-quotes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fpost-quotes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/post-quotes", "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/post-quotes', {'url': 'https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/post-quotes", {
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
	result, err := c.Run(ctx, "bluesky/post-quotes", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bluesky/post-quotes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI.  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This endpoint retrieves posts that quote a specified Bluesky post. Provide a post URL or AT URI to receive the quoting message text, author information, and engagement numbers. It also supplies a pagination cursor to browse through multiple pages of results.

### Use cases

- Track public discussion and reactions referencing a specific post.
- Identify influential accounts that quote a post with additional commentary.
- Monitor engagement metrics across all quote posts for sentiment analysis.
- Archive secondary conversations sparked by an announcement or thread.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/post-quotes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_0NgX1JxzQK5whhkcSz0R9g",
    "posts": [
      {
        "authorHandle": "parfait-test.bsky.social",
        "authorId": "did:plc:j42w4jbxkhrc53ad4juufdzz",
        "authorImage": "https://cdn.bsky.app/img/avatar/plain/did:plc:j42w4jbxkhrc53ad4juufdzz/bafkreicwdsmi6twgdavotpjoircibwbtlg42ql6x73swfy57qv3mukw5am",
        "authorName": null,
        "createdUtc": 1797991762,
        "id": "3n5cie73zhx22",
        "likes": 1,
        "quotes": 0,
        "replies": 0,
        "reposts": 0,
        "text": "https://parfait.social/did:plc:z72i7hdynmk6r22z27h6tvur/post/3l6oveex3ii2"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested post was located. |
| `data.nextCursor` | Pagination token used to retrieve the next page of quote posts. |
| `data.posts[].id` | Unique identifier of the quote post. |
| `data.posts[].text` | Content and message text of the quote post. |
| `data.posts[].createdUtc` | Unix timestamp in seconds indicating when the quote post was posted. |
| `data.posts[].authorHandle` | Handle of the user who quoted the post. |
| `data.posts[].authorId` | Decentralized Identifier (DID) of the quote author. |
| `data.posts[].likes` | Number of likes received by the quote post. |
| `data.posts[].reposts` | Number of reposts received by the quote post. |

### Notes

- Accepts standard Bluesky web URLs as well as at:// record URIs.
- Pass the nextCursor value into the cursor field of subsequent requests for pagination.
- The authorName field can return null if the user has not configured a display name.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/post-quotes.json`](../../../catalog/models/bluesky/post-quotes.json) · Store page: https://www.sandbase.ai/model/bluesky/post-quotes
