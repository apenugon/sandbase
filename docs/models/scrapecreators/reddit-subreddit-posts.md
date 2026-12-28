# ScrapeCreators Reddit Subreddit Posts API: pricing, parameters and code examples

`scrapecreators/reddit-subreddit-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/scrapecreators.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=scrapecreators%2Freddit-subreddit-posts#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Fetches posts from a subreddit with sorting and filtering options.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=scrapecreators%2Freddit-subreddit-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=scrapecreators%2Freddit-subreddit-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/reddit-subreddit-posts", "subreddit": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/reddit-subreddit-posts', {'subreddit': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("scrapecreators/reddit-subreddit-posts", {
  "subreddit": "coffee"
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
	result, err := c.Run(ctx, "scrapecreators/reddit-subreddit-posts", sandbase.Params{
		"subreddit": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/scrapecreators/reddit-subreddit-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort order.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `after` | string |  | After to get more posts. Get 'after' from previous response.  |
| `subreddit` | string | yes | Subreddit name (with or without r/ prefix or Reddit URL).  |
| `timeframe` | string |  | Timeframe to get posts from.  |

## Details

This API retrieves a list of posts from a specified subreddit along with engagement metrics and metadata. It requires a subreddit identifier and supports optional sorting, timeframe filtering, response trimming, and pagination tokens.

### Use cases

- Monitor newly published discussions and questions within a targeted community.
- Track engagement metrics like upvote ratios, score, and comment counts for trending topics.
- Archive historical text posts and URLs shared across a subreddit over a specific timeframe.
- Collect post identifiers to subsequently extract discussions using the post comments endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/reddit-subreddit-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"subreddit": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `subreddit` | string | Yes | Subreddit name (with or without r/ prefix or Reddit URL). |
| `sort` | string | No | Sort order. |
| `timeframe` | string | No | Timeframe to get posts from. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |
| `after` | string | No | After to get more posts. Get 'after' from previous response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "after": "t3_1y8xv8t",
  "posts": [
    {
      "author": "menschmaschine5",
      "author_fullname": "t2_a04m4",
      "created": 1797246081,
      "created_at_iso": "2026-12-14T11:01:21.000Z",
      "created_utc": 1797246081,
      "domain": "self.Coffee",
      "downs": 0,
      "id": "1ykka97",
      "is_video": false,
      "link_flair_text": null,
      "name": "t3_1ykka97",
      "num_comments": 8,
      "over_18": false,
      "permalink": "/r/Coffee/comments/1ykka97/mod_the_daily_question_thread/",
      "post_hint": "text",
      "score": 4,
      "selftext": "Welcome to the daily /r/Coffee question thread!\n\nThere are no stupid questions here, ask a question and get an answer! We all have to start somewhere and som...",
      "selftext_html": "<p>\n      Welcome to the daily&nbsp;<object role=\"none\"><a rpl=\"\" class=\"relative pointer-events-auto a\n  \n  \n  \n  \n  underline\n  \n  cursor-pointer\" href=\"ht...",
      "spoiler": false,
      "subreddit": "Coffee",
      "subreddit_id": "t5_2qhze",
      "subreddit_subscribers": 2486463,
      "title": "[MOD] The Daily Question Thread",
      "total_awards_received": 0,
      "ups": 4,
      "upvote_ratio": 0.8333333333333334,
      "url": "https://www.reddit.com/r/Coffee/comments/1ykka97/mod_the_daily_question_thread/"
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `success` | Indicates whether the request was successful. |
| `after` | Pagination token representing the ID of the last item in the current batch, used to fetch the next page. |
| `posts[].id` | Unique Reddit identifier for the submission. |
| `posts[].author` | Username of the Reddit account that authored the post. |
| `posts[].title` | Headline title of the subreddit submission. |
| `posts[].selftext` | Plain text content of the post body. |
| `posts[].created_at_iso` | Timestamp indicating when the post was created, formatted in ISO 8601 UTC. |
| `posts[].score` | Net vote score of the post, calculated as upvotes minus downvotes. |
| `posts[].num_comments` | Total count of comments submitted on the post. |
| `posts[].upvote_ratio` | Proportion of positive votes relative to total votes, represented as a decimal between 0 and 1. |

### Notes

- The `subreddit` parameter accepts plain community names (such as `coffee`), names with the `r/` prefix, or full Reddit URLs.
- To retrieve the next batch of posts, pass the `after` token from the response into the `after` request parameter.
- Set `trim` to `true` to receive a reduced payload with fewer metadata fields per post.
- To fetch replies for a specific submission, use the post ID with [scrapecreators/reddit-post-comments](/apis/scrapecreators/reddit-post-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/reddit-subreddit-posts.json`](../../../catalog/models/scrapecreators/reddit-subreddit-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/reddit-subreddit-posts
