# Gab Post Details API: pricing, parameters and code examples

`gab/post` · data API · Gab · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/gab.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gab%2Fpost#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get content, author information, media links, and engagement counts for an individual Gab post using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gab%2Fpost#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gab%2Fpost#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gab/post", "url": "https://gab.com/a/posts/116982017666460565"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gab/post', {'url': 'https://gab.com/a/posts/116982017666460565'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gab/post", {
  "url": "https://gab.com/a/posts/116982017666460565"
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
	result, err := c.Run(ctx, "gab/post", sandbase.Params{
		"url": "https://gab.com/a/posts/116982017666460565",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gab/post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The full URL of one Gab post, including its account path and post ID.  |

## Details

This endpoint returns detailed data for a single Gab post. It provides text content, attached media, author usernames, timestamps, and interaction statistics. Requests require the complete post URL.

### Use cases

- Track engagement counts such as likes, reposts, and replies for specific Gab posts.
- Archive post text and media attachments for recordkeeping and compliance.
- Extract author metadata and timestamps for social media research.
- Inspect individual posts linked from external platforms or web monitoring feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gab/post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://gab.com/a/posts/116982017666460565"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The full URL of one Gab post, including its account path and post ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post",
  "platform": "gab",
  "results": {
    "author_name": "Andrew Torba ✝️",
    "author_username": "a",
    "id": "116982017666460565",
    "like_count": 133,
    "media_urls": [
      "https://m3.gab.com/media_attachments/a1/f3/9f/a1f39f58a07a986c616aaea20cddeff2.jpg"
    ],
    "platform": "gab",
    "posted_at": "2026-07-25T18:25:31.686000+00:00",
    "reply_count": 12,
    "repost_count": 28,
    "text": "In the desktop web version of\nhttps://\ngab.ai\nyou can now edit docs, presentations, and spreadsheets with Gab AI right in the browser.",
    "url": "https://gab.com/a/posts/116982017666460565"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier for the post. |
| `results.author_name` | Display name of the account that posted the message. |
| `results.author_username` | Handle or username of the post author. |
| `results.text` | Raw text content of the post. |
| `results.posted_at` | Timestamp marking when the post was shared in ISO 8601 format. |
| `results.like_count` | Total number of likes on the post. |
| `results.repost_count` | Total number of reposts for the post. |
| `results.reply_count` | Total number of replies made to the post. |
| `results.media_urls[]` | Direct URL pointing to an attached media file. |

### Notes

- The input URL must include the full path with both the user handle and the post ID.
- Engagement statistics reflect counts at the moment of retrieval.
- The media list will be empty if the post contains only plain text.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gab/post.json`](../../../catalog/models/gab/post.json) · Store page: https://www.sandbase.ai/model/gab/post
