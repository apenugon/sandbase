# Lemmy Comment Details API: pricing, parameters and code examples

`lemmy/comment-detail` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fcomment-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get metadata and content for a single Lemmy comment using its ID or link. Returns the comment text, vote scores, reply counts, and author details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcomment-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcomment-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/comment-detail", "comment_id": "30561697"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/comment-detail', {'comment_id': '30561697'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/comment-detail", {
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
	result, err := c.Run(ctx, "lemmy/comment-detail", sandbase.Params{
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

Same call via the path form: `POST /v1/api/lemmy/comment-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `instance` | string |  | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read…  |
| `comment_id` | string | yes | The comment's numeric ID, or its link such as https://lemmy.zip/comment/30561697. The same comment has a different ID on each server: with an ID, set instance to the server it came from; a link needs no instance.  |

## Details

This endpoint retrieves full details for an individual Lemmy comment, including its vote counts, text body, and hierarchy depth. It requires a numeric comment ID or a full comment link. When passing a numeric ID, provide the instance domain where that ID originates.

### Use cases

- Track upvotes, downvotes, and reply totals on a specific comment over time.
- Retrieve the author username and instance profile link for a comment.
- Check the nesting depth and parent post ID within a discussion thread.
- Archive comment content and federation links across Lemmy servers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/comment-detail" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_detail",
  "platform": "lemmy",
  "results": {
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
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Numeric identifier of the comment on the queried server. |
| `results.text` | Raw text content of the comment. |
| `results.score` | Net vote score calculated by subtracting downvotes from upvotes. |
| `results.upvote_count` | Total number of upvotes received by the comment. |
| `results.downvote_count` | Total number of downvotes received by the comment. |
| `results.reply_count` | Total count of direct and nested replies to this comment. |
| `results.depth` | Nesting level of the comment in the discussion tree, where 1 indicates a top-level reply. |
| `results.author_username` | Username of the account that authored the comment. |
| `results.post_id` | Identifier of the post containing the comment. |

### Notes

- Pass either a numeric comment ID or a full URL link in the comment_id parameter.
- A comment has different IDs across different servers; specify the originating instance when providing a standalone numeric ID.
- Direct queries to servers such as lemmy.world, lemmy.ml, and sh.itjust.works are not supported; query their federated content through the default lemmy.zip instance.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/comment-detail.json`](../../../catalog/models/lemmy/comment-detail.json) · Store page: https://www.sandbase.ai/model/lemmy/comment-detail
