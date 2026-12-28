# Lemmy Post Details API: pricing, parameters and code examples

`lemmy/post-detail` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fpost-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed information about an individual Lemmy post, including vote counts, community data, author metadata, and cross-posts, using a post ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/post-detail", "post_id": "77300839"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/post-detail', {'post_id': '77300839'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/post-detail", {
  "post_id": "77300839"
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
	result, err := c.Run(ctx, "lemmy/post-detail", sandbase.Params{
		"post_id": "77300839",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | The post's numeric ID, or its link such as https://lemmy.zip/post/77300839. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance.  |
| `instance` | string |  | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read…  |

## Details

Retrieve a single Lemmy post with its score, comment count, external link previews, and federated cross-posts. The query requires a post ID or a direct post link, with an optional instance domain parameter if referencing an ID from outside lemmy.zip.

### Use cases

- Track engagement metrics such as vote scores and comment volumes for a discussion thread.
- Inspect federated cross-posts to find related threads across other Lemmy communities.
- Extract shared external links and associated media previews from a submission.
- Archive thread metadata and author profiles for research on federated network content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "77300839"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | Yes | The post's numeric ID, or its link such as https://lemmy.zip/post/77300839. The same post has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance. |
| `instance` | string | No | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read here; their content is also on lemmy.zip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "lemmy",
  "results": {
    "author_avatar_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Fpiefed-media.feddit.online%2Fusers%2FDI%2F6P%2FDI6Pls7yZVk8max.svg",
    "author_id": "31300873",
    "author_name": "Beep",
    "author_url": "https://feddit.online/u/Beep",
    "author_username": "Beep",
    "body": "cross-posted from: https://feddit.online/c/tech@feddit.online/p/2214068/researchers-develop-energy-efficient-llm-that-cuts-energy-use-96-and-uses-only-2-5-watt",
    "comment_count": 476,
    "community": "technology",
    "community_icon_url": "https://lemmy.world/pictrs/image/2a85bf08-5c07-4326-8dad-f549bfb2189e.png",
    "community_id": "1442",
    "community_title": "Technology",
    "cross_posts": [
      {
        "comment_count": 19,
        "community_name": "tech",
        "id": "77410735",
        "score": 65,
        "title": "Researchers develop energy-efficient LLM that cuts energy use 96% and uses only 2.5 watts to produce 100 words per second — approach ditches matrix multiplic...",
        "url": "https://lemmy.zip/post/77410735"
      }
    ],
    "downvote_count": 28,
    "embed_title": "Just a moment...",
    "external_url": "https://news.ucsc.edu/2026/12/worlds-most-energy-efficient-llm-uses-brain-inspired-chips/",
    "id": "77300839",
    "instance": "lemmy.zip",
    "is_featured": false,
    "is_locked": false,
    "is_nsfw": false,
    "origin_url": "https://feddit.online/c/technology@lemmy.world/p/2214069/researchers-develop-energy-efficient-llm-that-cuts-energy-use-96-and-uses-only-2-5-watt",
    "platform": "lemmy",
    "posted_at": "2026-12-21T12:33:48+00:00",
    "score": 935,
    "title": "Researchers develop energy-efficient LLM that cuts energy use 96% and uses only 2.5 watts to produce 100 words per second — approach ditches matrix multiplic...",
    "upvote_count": 963,
    "url": "https://lemmy.zip/post/77300839"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The numeric identifier of the post on the queried instance. |
| `results.title` | The title or headline of the submission. |
| `results.body` | The text content or markdown body of the post. |
| `results.score` | The net score calculated from total upvotes and downvotes. |
| `results.comment_count` | The number of comments attached to the post. |
| `results.community_title` | The display name of the community where the post resides. |
| `results.author_username` | The username of the account that posted the submission. |
| `results.external_url` | The outbound URL linked in the submission, if applicable. |
| `results.cross_posts[].id` | The post identifier of a cross-posted copy on another community. |

### Notes

- The post_id field accepts either a raw numeric ID or a full post URL like https://lemmy.zip/post/77300839.
- Because post IDs differ across servers, supply the matching instance parameter when providing a numeric ID from a server other than lemmy.zip.
- Direct queries to instances such as lemmy.world, lemmy.ml, and programming.dev are unsupported, but their federated posts are accessible via lemmy.zip.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/post-detail.json`](../../../catalog/models/lemmy/post-detail.json) · Store page: https://www.sandbase.ai/model/lemmy/post-detail
