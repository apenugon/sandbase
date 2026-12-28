# Substack Post Comments API: pricing, parameters and code examples

`substack/comments` · data API · Substack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/substack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=substack%2Fcomments#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List comments, replies, like counts, and commenter profiles from a specific Substack post URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/comments", "url": "https://astralcodexten.substack.com/p/highlights-from-the-comments-on-the-491"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('substack/comments', {'url': 'https://astralcodexten.substack.com/p/highlights-from-the-comments-on-the-491'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("substack/comments", {
  "url": "https://astralcodexten.substack.com/p/highlights-from-the-comments-on-the-491"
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
	result, err := c.Run(ctx, "substack/comments", sandbase.Params{
		"url": "https://astralcodexten.substack.com/p/highlights-from-the-comments-on-the-491",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/substack/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target Substack resource link. Use publication homepages for publication and publication_posts, or direct /p/ post links for post and comments. The publication action requires a URL containing a…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves comments and nested replies from an individual Substack article. Provide the full URL of the target post to access commenter profiles, timestamps, like counts, and message bodies. Use pagination tokens to traverse through extensive discussion threads.

### Use cases

- Analyze reader sentiment and community reactions on specific newsletter articles.
- Extract top-liked reader responses to gauge engagement trends across topics.
- Track reader discussions and nested conversation trees underneath an article.
- Archive community discussions for offline research and text analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/substack/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://astralcodexten.substack.com/p/highlights-from-the-comments-on-the-491"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target Substack resource link. Use publication homepages for publication and publication_posts, or direct /p/ post links for post and comments. The publication action requires a URL containing a recognizable Substack handle (custom domains may not parse), whereas publication_posts accepts custom domain links directly. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 20,
  "next_page_token": "pt1.RZ7UY-RADx86Dpiv8drziUcY_hwju5ved0TCEEEDunCs1pVHFGCGNcW8gBwfROrnmfWRCkIHwVtUXdRXMejXgHJ3eKGM5mxH7iW-cruC1TtIkC2SQylMVerNxncxGDZN5RPUIb6kBj5ZY8NIrRKQEyfol...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "substack",
  "results": [
    {
      "author_name": "Calvin Blick",
      "author_username": "calvin817151",
      "id": 322400513,
      "is_author": false,
      "is_pinned": false,
      "is_reply": false,
      "like_count": 2,
      "platform": "substack",
      "posted_at": "2026-08-25T16:25:19.955000+00:00",
      "text": "I think the answer about simulation theory makes simulation theory sound even dumber than it already does. \"Unlike those superstitious believers, I believe (..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numerical identifier for the comment. |
| `results[].author_name` | The display name of the user who posted the comment. |
| `results[].author_username` | The Substack handle of the user who posted the comment. |
| `results[].is_reply` | A boolean indicating whether this comment is a response to an earlier comment. |
| `results[].reply_to_id` | The identifier of the parent comment when the entry is a direct reply. |
| `results[].like_count` | The total number of likes received on the comment. |
| `results[].posted_at` | The timestamp indicating when the comment was logged, formatted in ISO 8601. |
| `results[].text` | The text content of the comment. |
| `next_page_token` | The token required to request the subsequent batch of comments. |

### Notes

- Supply a direct post URL containing the /p/ path segment.
- The limit parameter accepts values from 1 to 100, defaulting to 20 items per request.
- Pass the returned next_page_token into page_token to fetch subsequent pages; tokens expire after 24 hours.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/substack/comments.json`](../../../catalog/models/substack/comments.json) · Store page: https://www.sandbase.ai/model/substack/comments
