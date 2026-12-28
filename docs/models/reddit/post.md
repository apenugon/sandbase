# Reddit Post API: pricing, parameters and code examples

`reddit/post` · data API · Reddit · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/reddit.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=reddit%2Fpost#inspect)

**Price:** about $0.0005 per call · **Modes:** sync

Fetch a single Reddit post by URL, including its full body text, score, comment count, upvote ratio, and subreddit, as normalized JSON.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0005**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fpost#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fpost#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reddit/post", "url": "https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reddit/post', {'url': 'https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("reddit/post", {
  "url": "https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/"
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
	result, err := c.Run(ctx, "reddit/post", sandbase.Params{
		"url": "https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/reddit/post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Reddit post URL on reddit.com, e.g. "https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/". The /r/<subreddit>/comments/<id>/, /user/<name>/comments/<id>/, /comments/<id>/ and…  |

## Details

Returns one Reddit post as JSON, including its title, full body text, author, score, comment count, upvote ratio, and subreddit. It needs a single Reddit post `url` on reddit.com.

### Use cases

- Archive the text and score of a specific Reddit thread for a research dataset.
- Check how well a linked post performed by reading its `score`, `numComments`, and `upvoteRatio`.
- Flag NSFW or locked posts before showing them in a content feed.
- Resolve a post URL to its `id`, `subreddit`, and `author` for later lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reddit/post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Reddit post URL on reddit.com, e.g. "https://www.reddit.com/r/IAmA/comments/z1c9z/i_am_barack_obama_president_of_the_united_states/". The /r/<subreddit>/comments/<id>/, /user/<name>/comments/<id>/, /comments/<id>/ and /g |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "author": "PresidentObama",
    "authorId": "8t1cq",
    "body": "Hi, I’m Barack Obama, President of the United States. Ask me anything. I’ll be t…",
    "createdUtc": 1346270496,
    "domain": "self.IAmA",
    "editedUtc": 1346276503,
    "id": "z1c9z",
    "image": "https://external-preview.redd.it/KftOKw5o_G5ug7ENkLFbplFDpcApH0MvkQoOQD4nKng.jpg…",
    "isArchived": true,
    "isLocked": false,
    "isNsfw": false,
    "numComments": 22716
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.title` | Title of the post. |
| `data.body` | Full text of the post. Link or image posts may have little or no text here. |
| `data.author / data.authorId` | Username of the post author and the author's ID. |
| `data.subreddit` | Name of the subreddit the post belongs to, without the `r/` prefix. |
| `data.score / data.numComments` | Net score of the post and the number of comments on it. |
| `data.upvoteRatio` | Share of votes that were upvotes, as a decimal between 0 and 1. |
| `data.createdUtc / data.editedUtc` | Creation time and last edit time of the post, as Unix timestamps in seconds. |
| `data.isArchived / data.isLocked / data.isNsfw` | Boolean flags for archived, locked, and NSFW status. |
| `data.permalink / data.url` | Path of the post on Reddit and its full URL. |
| `found` | `true` when the post was found. A lookup that finds nothing returns `found: false`. |

### Notes

- Send the post link in `url`. The `/r/<subreddit>/comments/<id>/`, `/user/<name>/comments/<id>/`, `/comments/<id>/` and `/gallery/<id>` forms are accepted. Share links and links to other sites are refused as invalid input.
- The post `id` is the short code in the URL, such as `z1c9z`.
- To read the replies to a post, call [Reddit Post Comments](/apis/reddit/post-comments).
- To list more posts from the same community, call [Reddit Subreddit Posts](/apis/reddit/subreddit-posts).

### Pricing

Billed at the actual cost of each call, about $0.0005 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reddit/post.json`](../../../catalog/models/reddit/post.json) · Store page: https://www.sandbase.ai/model/reddit/post
