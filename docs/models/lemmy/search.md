# Lemmy Post Search API: pricing, parameters and code examples

`lemmy/search` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Lemmy posts across federated instances by keyword. Returns matching posts with engagement metrics, community details, and author metadata.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/search", "keyword": "self hosting"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/search', {'keyword': 'self hosting'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/search", {
  "keyword": "self hosting"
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
	result, err := c.Run(ctx, "lemmy/search", sandbase.Params{
		"keyword": "self hosting",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies the search term for the Lemmy search action, which executes on the designated instance rather than guaranteeing a complete search across all federated instances.  |
| `instance` | string |  | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name.  |
| `top_range` | string |  | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint queries a designated Lemmy instance for posts matching a keyword. It returns post content, author information, vote metrics, and community links. Requests require a keyword and can optionally specify a target instance domain, sort order, and score timeframe.

### Use cases

- Track mentions of specific open-source software tools across federated communities.
- Monitor user discussions and sentiment regarding privacy-focused topics.
- Gather high-scoring community guides and self-hosting recommendations.
- Index federated Lemmy discussions into an external knowledge base.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "self hosting"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term for the Lemmy search action, which executes on the designated instance rather than guaranteeing a complete search across all federated instances. |
| `instance` | string | No | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments. |
| `top_range` | string | No | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.QesyqKvfIRhMyzHmVf2Q6LSSSZGWEuAL3w8AyN4L_dpBZ-lMqAjIIhNNQ1sV-Pu1s-Tw88W7Ye5khmBda0pnsF0yai6cAH29c-7eIKZv5EBJY4n3tQETxERjw4y8pZGSlgYwgwnQfD1tmFLNhfH8QVTjl...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_url": "https://mastodon.uno/users/emanuelegori",
      "author_username": "emanuelegori",
      "body": "Deezer sta rivalutando l'accesso alla sua API pubblica e al portale sviluppatori. Nessuna decisione ufficiale per ora, ma vari sviluppatori riportano una chi...",
      "comment_count": 0,
      "community": "internet",
      "community_url": "https://diggita.com/c/internet",
      "downvote_count": 0,
      "instance": "lemmy.world",
      "is_featured": false,
      "is_locked": false,
      "is_nsfw": false,
      "platform": "lemmy",
      "posted_at": "2026-12-27T08:39:39+00:00",
      "score": 1,
      "title": "Deezer sta rivalutando l'accesso alla sua API pubblica e al portale sviluppatori. Nessuna decisione ufficiale per ora, ma vari sviluppatori riportano una chi...",
      "upvote_count": 1,
      "url": "https://mastodon.uno/users/emanuelegori/statuses/117857372016375756"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of post items returned in the current response. |
| `next_page_token` | The token to supply in subsequent requests to retrieve the next page of results. |
| `results[].author_username` | The username of the account that submitted the post. |
| `results[].body` | The text content or description of the post. |
| `results[].comment_count` | The total number of comments submitted on the post. |
| `results[].community` | The name of the community where the post appears. |
| `results[].score` | The net vote score calculated from upvotes and downvotes. |
| `results[].url` | The direct web address for the post or linked status. |

### Notes

- The limit parameter accepts values from 1 to 200, defaulting to 20.
- Pagination uses next_page_token, which remains valid for 24 hours.
- Optional fields such as upvote_count, downvote_count, author_url, and embed_title may be absent on certain responses.
- Omitting the instance defaults to lemmy.world, though federated queries may read from alternate instances indicated by the instance and url fields.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/search.json`](../../../catalog/models/lemmy/search.json) · Store page: https://www.sandbase.ai/model/lemmy/search
