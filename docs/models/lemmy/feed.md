# Lemmy Feed Posts API: pricing, parameters and code examples

`lemmy/feed` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Ffeed#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List posts from a Lemmy instance feed with options to filter by sort order and score time window.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Ffeed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Ffeed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/feed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/feed', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/feed", {});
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
	result, err := c.Run(ctx, "lemmy/feed", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `instance` | string |  | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name.  |
| `top_range` | string |  | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves a list of posts from a federated Lemmy feed, including author details, community names, engagement metrics, and media links. It accepts parameters for the target instance domain, sort mode, time range for top posts, and pagination tokens. When an instance is omitted, it defaults to lemmy.world or reads federated posts across connected nodes.

### Use cases

- Monitoring trending discussions across federated Lemmy communities.
- Aggregating external links and discussion threads for topic dashboards.
- Tracking post engagement metrics such as scores, upvotes, and comment counts.
- Ingesting fresh community submissions into custom feed readers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/feed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `instance` | string | No | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments. |
| `top_range` | string | No | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "feed",
  "count": 20,
  "next_page_token": "pt1.v0qAHTy64fqQ23tndHpyhEOD6XTj3IEbeKfJaPmbZpEOp3a2DwkVVzbvIuJw-k2HCxQn4k6ClVzFa7n28T8yfupMGkX-cF1hf2dR_vam5B9psh0UY9iSXtGElVFeqMWm98Kbt3mX-FOoEkftFNNbDLYuk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_url": "https://lemmy.world/u/LeftReddit2",
      "author_username": "LeftReddit2",
      "body": "Rachel tryna say this shit, but fuck everybody else.\n\n![](https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.world%2Fpictrs%2Fimage%2Ff0cd85b3-2218...",
      "comment_count": 289,
      "community": "lemmyshitpost",
      "community_url": "https://lemmy.zip/c/lemmyshitpost",
      "downvote_count": 17,
      "external_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.world%2Fpictrs%2Fimage%2Fa7d9eea0-72b1-4163-92da-0d1a8ca9d2b7.png",
      "id": "77596399",
      "instance": "lemmy.zip",
      "is_featured": false,
      "is_locked": false,
      "is_nsfw": false,
      "platform": "lemmy",
      "posted_at": "2026-12-25T22:26:50+00:00",
      "score": 750,
      "thumbnail_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.world%2Fpictrs%2Fimage%2Fa7d9eea0-72b1-4163-92da-0d1a8ca9d2b7.png",
      "title": "I just image what I could have achieved. The mistakes I wouldn't make.",
      "upvote_count": 767,
      "url": "https://lemmy.zip/post/77596399"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the post on the instance. |
| `results[].title` | The title or headline of the post. |
| `results[].body` | The markdown text content of the post. |
| `results[].community` | The name of the community where the post resides. |
| `results[].author_username` | The username of the account that posted the item. |
| `results[].score` | The net score of the post, calculated from upvotes and downvotes. |
| `results[].comment_count` | The total number of comments on the post. |
| `results[].external_url` | The target URL when the post links to an external web page or media item. |
| `next_page_token` | The token to supply in the subsequent call to fetch the next page of results. |

### Notes

- Pagination uses next_page_token, which is valid for 24 hours and is absent on the final page.
- The limit parameter controls the number of items returned, ranging from 1 to 100 with a default of 20.
- The top_range parameter only takes effect when sort is set to top.
- Supplying a full URL for the instance parameter automatically reduces the value to its hostname.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/feed.json`](../../../catalog/models/lemmy/feed.json) · Store page: https://www.sandbase.ai/model/lemmy/feed
