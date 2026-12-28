# Lemmy Comment Replies API: pricing, parameters and code examples

`lemmy/comment-replies` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fcomment-replies#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

Get a Lemmy comment and its nested replies up to eight levels deep using a comment ID or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcomment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcomment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/comment-replies", "comment_id": "30561697"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/comment-replies', {'comment_id': '30561697'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/comment-replies", {
  "comment_id": "30561697"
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
	result, err := c.Run(ctx, "lemmy/comment-replies", sandbase.Params{
		"comment_id": "30561697",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `instance` | string |  | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read…  |
| `comment_id` | string | yes | The comment's numeric ID, or its link such as https://lemmy.zip/comment/30561697. The same comment has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance.  |

## Details

This endpoint returns a target comment along with its discussion thread up to eight levels deep. It accepts a comment ID or full comment link, with an optional instance domain and result limit. The first item in the results represents the root comment, and subsequent items include depth and parent identifiers to rebuild the conversation tree.

### Use cases

- Extract conversation threads under a specific Lemmy comment for sentiment analysis.
- Reconstruct hierarchical comment trees for display in external forum readers.
- Track user feedback and follow-up discussions on announcements across federated communities.
- Audit user interactions and conversation depth within a specific comment branch.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "30561697"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | The comment's numeric ID, or its link such as https://lemmy.zip/comment/30561697. The same comment has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance. |
| `instance` | string | No | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read here; their content is also on lemmy.zip. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_replies",
  "count": 20,
  "platform": "lemmy",
  "results": [
    {
      "author_id": "16290844",
      "author_name": "Fiery",
      "author_url": "https://lemmy.dbzer0.com/u/Fiery",
      "author_username": "Fiery",
      "community": "lemmyshitpost",
      "depth": 1,
      "downvote_count": 5,
      "id": "30561697",
      "instance": "lemmy.zip",
      "origin_url": "https://lemmy.dbzer0.com/comment/29669848",
      "platform": "lemmy",
      "post_id": "75839401",
      "post_title": "PSA",
      "posted_at": "2026-11-28T23:07:08+00:00",
      "reply_count": 61,
      "score": 277,
      "text": "I'd rather people vibecode a website for their event than have to go to a big social media platform controlled by a billionaire.",
      "upvote_count": 282,
      "url": "https://lemmy.zip/comment/30561697"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of comment records returned in the current response. |
| `results[].id` | Unique identifier of the comment on the queried server instance. |
| `results[].parent_comment_id` | Identifier of the parent comment, omitted on the root comment. |
| `results[].depth` | Nesting level of the comment within the thread hierarchy, starting at 1 for the root comment. |
| `results[].reply_count` | Total count of direct and indirect replies under this comment. |
| `results[].author_username` | Username of the account that posted the comment. |
| `results[].text` | Markdown or plain text body of the comment. |
| `results[].score` | Net vote score calculated by subtracting downvotes from upvotes. |

### Notes

- The first item in the results array is the root comment specified in the request.
- Comment IDs vary across different Lemmy servers; provide the source server in the instance parameter when using a numeric ID, or provide a full URL.
- Responses contain at most 20 comments up to eight levels deep in a single request.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/comment-replies.json`](../../../catalog/models/lemmy/comment-replies.json) · Store page: https://www.sandbase.ai/model/lemmy/comment-replies
