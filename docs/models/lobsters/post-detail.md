# Lobsters Story Details API: pricing, parameters and code examples

`lobsters/post-detail` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Fpost-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, scores, tags, and external links for a single Lobsters story using its URL or short code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/post-detail", "url": "https://lobste.rs/s/5kmyma"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/post-detail', {'url': 'https://lobste.rs/s/5kmyma'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/post-detail", {
  "url": "https://lobste.rs/s/5kmyma"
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
	result, err := c.Run(ctx, "lobsters/post-detail", sandbase.Params{
		"url": "https://lobste.rs/s/5kmyma",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Lobsters story link such as https://lobste.rs/s/5kmyma, with or without the title part, or just the short code 5kmyma. Other forms are rejected.  |

## Details

This endpoint returns details for an individual Lobsters story, including author information, submission timestamp, net score, and comment count. It accepts either a full Lobsters story link or just the story short code. The response provides the list row attributes for the item excluding site rank.

### Use cases

- Monitor engagement levels and comment activity for a specific tech discussion.
- Archive submission metadata, category tags, and target URLs for research.
- Track the net score reception of an article on the platform over time.
- Verify community tags and author identity associated with a shared link.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://lobste.rs/s/5kmyma"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Lobsters story link such as https://lobste.rs/s/5kmyma, with or without the title part, or just the short code 5kmyma. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "lobsters",
  "results": {
    "author_username": "ohrv",
    "collected_at": "2026-12-27T08:40:51+00:00",
    "comment_count": 48,
    "id": "5kmyma",
    "links": [
      "https://ohadravid.github.io/posts/2026-11-list-of-slop/"
    ],
    "platform": "lobsters",
    "posted_at": "2026-12-01T15:42:22+00:00",
    "tags": [
      "practices"
    ],
    "title": "The Big List of Slop",
    "upvote_count": 191,
    "url": "https://lobste.rs/s/5kmyma/big_list_slop"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique short code identifier for the story. |
| `results.title` | The headline of the submitted story. |
| `results.author_username` | The username of the account that submitted the story. |
| `results.posted_at` | The ISO 8601 timestamp when the story was submitted. |
| `results.upvote_count` | The net score of the submission, representing upvotes minus downvotes. |
| `results.comment_count` | The total number of comments on the story. |
| `results.links[]` | External web addresses linked by the submission. |
| `results.tags[]` | Topic tags assigned to classify the story. |
| `results.url` | The canonical URL of the story on Lobsters. |

### Notes

- The url input accepts a full story URL with or without the title slug, or just the short code identifier.
- Unrecognized or malformed URL patterns are rejected.
- The upvote_count field represents the net score rather than separate upvote and downvote metrics.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/post-detail.json`](../../../catalog/models/lobsters/post-detail.json) · Store page: https://www.sandbase.ai/model/lobsters/post-detail
