# Bluesky Post Search API: pricing, parameters and code examples

`bluesky/search` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fsearch#inspect)

**Price:** variable (reference: $0.00282) · **Modes:** sync

Search public Bluesky posts by keyword, sorted by recency or engagement rank. Returns post content, author details, and counts for likes, replies, reposts, and quotes.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00282**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/search", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/search', {'query': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/search", {
  "query": "coffee"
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
	result, err := c.Run(ctx, "bluesky/search", sandbase.Params{
		"query": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | latest (newest first, the default) or top (Bluesky's ranking). one of: `latest`, `top`; default `"latest"` |
| `query` | string | yes | Words to search for in posts, e.g. "coffee".  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This endpoint retrieves public Bluesky posts matching a given search query. It outputs message text, timestamps, author metadata, and interaction metrics. Users can specify sorting preferences and navigate result sets using pagination tokens.

### Use cases

- Track brand mentions and discussions across public conversations on Bluesky.
- Collect real-time public commentary on breaking news and trending topics.
- Identify influential accounts discussing specific keywords based on post interaction metrics.
- Gather text datasets for natural language processing and social sentiment analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Words to search for in posts, e.g. "coffee". |
| `sort` | string | No | latest (newest first, the default) or top (Bluesky's ranking). |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_WJjWKp9E59xKolxun4o6ZA",
    "posts": [
      {
        "authorHandle": "coffeelabadvisor.bsky.social",
        "authorId": "did:plc:e2v5lqjh2gnw2gweuezbzd5l",
        "authorImage": "https://cdn.bsky.app/img/avatar/plain/did:plc:e2v5lqjh2gnw2gweuezbzd5l/bafkreia2esxpt3k4mogsonrytsmaqwxv2w7qmnzzhxnftjrhusr7mzqr4i",
        "authorName": "CoffeeLabAdvisor",
        "createdUtc": 1798346573,
        "id": "3n5msserywv2o",
        "likes": 0,
        "quotes": 0,
        "replies": 0,
        "reposts": 0,
        "text": "Cuban coffee — café cubano, or cafecito — is espresso-style coffee sweetened by whipping sugar with the first drops of the brew into espumita.\nMore on this 👉..."
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the search request returned matching posts. |
| `data.nextCursor` | Opaque cursor string used to fetch the subsequent page of results. |
| `data.posts[].id` | Unique identifier of the post. |
| `data.posts[].text` | Raw text content of the post. |
| `data.posts[].createdUtc` | Unix timestamp in seconds recording when the post appeared. |
| `data.posts[].authorHandle` | Bluesky handle of the post's author. |
| `data.posts[].authorId` | Decentralized identifier (DID) corresponding to the post author. |
| `data.posts[].likes` | Total count of likes accumulated by the post. |
| `data.posts[].replies` | Total count of replies to the post. |
| `data.posts[].reposts` | Total count of times the post has been reposted. |

### Notes

- Sort order defaults to 'latest' for newest posts first, but accepts 'top' to rank by Bluesky's relevance algorithm.
- Omit the 'cursor' parameter on the first query and pass 'nextCursor' from the response into 'cursor' for subsequent pages.
- When no posts match the query criteria, 'found' returns false and the posts array is empty.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00282 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/search.json`](../../../catalog/models/bluesky/search.json) · Store page: https://www.sandbase.ai/model/bluesky/search
