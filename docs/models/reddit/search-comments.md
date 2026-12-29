# Reddit Comment Search by Keyword API: pricing, parameters and code examples

`reddit/search-comments` · data API · Reddit · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/reddit.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=reddit%2Fsearch-comments#inspect)

**Price:** variable (reference: $0.00282) · **Modes:** sync

Search Reddit comments across all subreddits by keyword and retrieve comment text, author, score, and associated post details. Input a search query and an optional pagination cursor.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00282**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fsearch-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fsearch-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reddit/search-comments", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reddit/search-comments', {'query': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("reddit/search-comments", {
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
	result, err := c.Run(ctx, "reddit/search-comments", sandbase.Params{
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

Same call via the path form: `POST /v1/api/reddit/search-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Words to search for in comments, e.g. "coffee".  |
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |

## Details

This API searches Reddit comments matching a given keyword query across all subreddits. It returns comment bodies, authors, scores, timestamps, and details about the parent post including title and URL. You provide a search string and can supply a cursor to paginate through subsequent result pages.

### Use cases

- Monitor brand mentions and sentiment in public Reddit discussions.
- Track community feedback on specific product categories or topics over time.
- Identify influential commenters discussing niche subjects across multiple subreddits.
- Aggregate public opinions and quotes for academic or market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reddit/search-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Words to search for in comments, e.g. "coffee". |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "comments": [
      {
        "author": "B0Ooyaz",
        "body": "This guy manages a coffee shop nearby that didn't get its milk delivery on Christmas eve, and needs to keep lattes on the menu.",
        "createdUtc": 1798139555,
        "id": "19umbi3tjwdb8",
        "postId": "1ysshuo",
        "postTitle": "Man purchasing two full shopping carts of milk in Christmas Eve",
        "postUrl": "https://www.reddit.com/r/mildlyinteresting/comments/1ysshuo/man_purchasing_two_full_shopping_carts_of_milk_in/",
        "score": 28141,
        "subreddit": "mildlyinteresting",
        "url": "https://www.reddit.com/r/mildlyinteresting/comments/1ysshuo/man_purchasing_two_full_shopping_carts_of_milk_in/19umbi3tjwdb8/"
      }
    ],
    "nextCursor": "cur_-HtUz5dK9VuKTLo-0kPaYQ"
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether matching comments were discovered for the query. |
| `data.comments[].id` | Unique identifier of the Reddit comment. |
| `data.comments[].author` | Username of the account that posted the comment. |
| `data.comments[].body` | Full plain text content of the comment. |
| `data.comments[].score` | Net upvote score of the comment. |
| `data.comments[].createdUtc` | Unix timestamp in seconds when the comment was posted. |
| `data.comments[].subreddit` | Name of the subreddit where the comment was posted. |
| `data.comments[].postId` | Identifier of the submission thread that contains the comment. |
| `data.comments[].postTitle` | Title of the submission thread containing the comment. |
| `data.nextCursor` | Opaque cursor token used to request the next page of search results. |

### Notes

- Omit the cursor parameter on the initial request to fetch the first page of results.
- Pass the nextCursor value into the cursor parameter to navigate to subsequent pages.
- The found field indicates true when results match the provided query.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00282 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reddit/search-comments.json`](../../../catalog/models/reddit/search-comments.json) · Store page: https://www.sandbase.ai/model/reddit/search-comments
